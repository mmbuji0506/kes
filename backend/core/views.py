import json
import re
from datetime import date, timedelta
from decimal import Decimal

from django.contrib.auth import authenticate, get_user_model, login, logout
from django.db import IntegrityError, transaction
from django.db.models import Count, Sum
from django.http import JsonResponse
from django.middleware.csrf import get_token
from django.utils.decorators import method_decorator
from django.utils import timezone
from django.views.decorators.csrf import csrf_protect
from rest_framework import status
from rest_framework.exceptions import NotFound
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.throttling import AnonRateThrottle
from rest_framework.views import APIView

from .models import AuditEvent, Business, ImportBatch, Membership, TransactionRecord
from .pagination import BusinessImportPagination
from .permissions import business_membership
from .serializers import ImportBatchSerializer, MembershipSerializer, RegistrationSerializer
from .services.csv_imports import (
    CsvInputError,
    normalize_filename,
    parse_upload,
    validate_mapping,
    validate_rows,
)

User = get_user_model()


def error_response(code, message, details=None, http_status=status.HTTP_400_BAD_REQUEST):
    return Response({"error": {"code": code, "message": message, "details": details or {}}}, status=http_status)


def csv_error_response(exc):
    return error_response(exc.code, exc.message, exc.details, exc.status)


class AuthThrottle(AnonRateThrottle):
    scope = "auth"


class HealthView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]
    throttle_classes = []

    def get(self, request):
        return Response({"status": "ok"})


class CsrfTokenView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]
    throttle_classes = []

    def get(self, request):
        return Response({"csrf_token": get_token(request)})


@method_decorator(csrf_protect, name="dispatch")
class RegisterView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]
    throttle_classes = [AuthThrottle]

    def post(self, request):
        serializer = RegistrationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.validated_data["email"]
        try:
            with transaction.atomic():
                user = User.objects.create_user(username=email, email=email, password=serializer.validated_data["password"])
                business = Business.objects.create(name=serializer.validated_data["business_name"])
                Membership.objects.create(business=business, user=user, role=Membership.Role.OWNER)
        except IntegrityError:
            return error_response("registration_failed", "Could not create an account with these details.", http_status=status.HTTP_400_BAD_REQUEST)
        login(request, user)
        return Response({"user": {"id": user.pk, "email": user.email}}, status=status.HTTP_201_CREATED)


@method_decorator(csrf_protect, name="dispatch")
class LoginView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]
    throttle_classes = [AuthThrottle]

    def post(self, request):
        email = str(request.data.get("email", "")).strip().lower()
        password = request.data.get("password", "")
        user = authenticate(request, username=email, password=password)
        if user is None or not user.is_active:
            return error_response("invalid_credentials", "Email or password is incorrect.", http_status=status.HTTP_400_BAD_REQUEST)
        login(request, user)
        return Response({"user": {"id": user.pk, "email": user.email}})


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        logout(request)
        return Response(status=status.HTTP_204_NO_CONTENT)


class CurrentUserView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        memberships = Membership.objects.select_related("business").filter(user=request.user)
        return Response({
            "id": request.user.pk,
            "email": request.user.email,
            "businesses": MembershipSerializer(memberships, many=True).data,
        })


class BusinessListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        memberships = Membership.objects.select_related("business").filter(user=request.user)
        results = []
        for membership in memberships:
            business = membership.business
            results.append({"id": str(business.id), "name": business.name, "created_at": business.created_at, "role": membership.role})
        return Response(results)


class CsvPreviewView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        business_id = request.data.get("business_id")
        business_membership(request.user, business_id, [Membership.Role.OWNER, Membership.Role.ANALYST])
        if str(request.data.get("data_authorized", "false")).lower() != "true":
            return error_response("data_authorization_required", "Confirm that you are authorized to upload this business data for preview.")
        upload = request.FILES.get("file")
        if upload is None:
            return error_response("file_required", "Choose a CSV file.")
        try:
            parsed = parse_upload(upload)
        except CsvInputError as exc:
            return csv_error_response(exc)
        sample = [dict(zip(parsed.headers, row)) for _, row in parsed.rows[:10]]
        return Response({
            "headers": parsed.headers,
            "sample_rows": sample,
            "row_count": len(parsed.rows),
            "blank_rows": parsed.blank_rows,
            "supported_fields": ["date", "amount", "quantity", "product", "branch"],
        })


class ImportListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        membership = business_membership(request.user, request.query_params.get("business_id"))
        batches = ImportBatch.objects.filter(business=membership.business).select_related("created_by")
        paginator = BusinessImportPagination()
        page = paginator.paginate_queryset(batches, request, view=self)
        return paginator.get_paginated_response(ImportBatchSerializer(page, many=True).data)

    def post(self, request):
        membership = business_membership(request.user, request.data.get("business_id"), [Membership.Role.OWNER, Membership.Role.ANALYST])
        upload = request.FILES.get("file")
        if upload is None:
            return error_response("file_required", "Choose a CSV file.")
        if str(request.data.get("data_authorized", "false")).lower() != "true":
            return error_response("data_authorization_required", "Confirm that you are authorized to import this business data.")
        try:
            parsed = parse_upload(upload)
            mapping_raw = request.data.get("mapping")
            mapping = json.loads(mapping_raw) if isinstance(mapping_raw, str) else mapping_raw
            mapping = validate_mapping(mapping, parsed.headers)
            currency_code = str(request.data.get("currency_code", "TZS")).strip().upper()
            if len(currency_code) != 3 or not currency_code.isalpha() or not currency_code.isascii():
                raise CsvInputError("invalid_currency", "Enter a three-letter currency code such as TZS.")
            records, issues, issue_count, duplicate_rows = validate_rows(parsed, mapping)
            if issue_count:
                raise CsvInputError(
                    "row_validation_failed",
                    "No records were imported. Correct the invalid rows and upload the file again.",
                    {"error_count": issue_count, "errors": issues, "more_errors_available": issue_count > len(issues)},
                )
            if duplicate_rows and str(request.data.get("confirm_duplicates", "false")).lower() != "true":
                raise CsvInputError(
                    "duplicate_rows_confirmation_required",
                    "Exact duplicate rows were found. Confirm whether to import all rows as provided.",
                    {"duplicate_row_count": duplicate_rows},
                    status=status.HTTP_409_CONFLICT,
                )
        except json.JSONDecodeError as exc:
            return error_response("invalid_mapping", "The mapping must be valid JSON.")
        except CsvInputError as exc:
            return csv_error_response(exc)

        try:
            with transaction.atomic():
                batch = ImportBatch.objects.create(
                    business=membership.business,
                    created_by=request.user,
                    original_filename=normalize_filename(upload.name),
                    file_sha256=parsed.sha256,
                    field_mapping=mapping,
                    currency_code=currency_code,
                    row_count=len(records),
                    duplicate_row_count=duplicate_rows,
                    blank_row_count=parsed.blank_rows,
                )
                TransactionRecord.objects.bulk_create([
                    TransactionRecord(import_batch=batch, **record) for record in records
                ], batch_size=500)
                AuditEvent.objects.create(
                    business=membership.business,
                    actor=request.user,
                    action=AuditEvent.Action.IMPORT_CREATED,
                    target_id=str(batch.id),
                    metadata={"row_count": len(records), "duplicate_row_count": duplicate_rows, "currency_code": currency_code},
                )
        except IntegrityError:
            return error_response(
                "file_already_imported",
                "This exact file has already been imported for this business.",
                http_status=status.HTTP_409_CONFLICT,
            )
        return Response(ImportBatchSerializer(batch).data, status=status.HTTP_201_CREATED)


class ImportDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get_batch(self, request, batch_id, allowed_roles=None):
        business_id = request.query_params.get("business_id") or request.data.get("business_id")
        membership = business_membership(request.user, business_id, allowed_roles)
        batch = ImportBatch.objects.filter(id=batch_id, business=membership.business).select_related("created_by").first()
        if batch is None:
            raise NotFound("Import not found.")
        return membership, batch

    def get(self, request, batch_id):
        _, batch = self.get_batch(request, batch_id)
        rows = batch.records.order_by("source_row_number").values(
            "source_row_number", "transaction_date", "product_name", "quantity", "amount", "branch_name"
        )[:20]
        data = ImportBatchSerializer(batch).data
        data["sample_records"] = [
            {**row, "transaction_date": row["transaction_date"].isoformat(), "quantity": str(row["quantity"]) if row["quantity"] is not None else None, "amount": str(row["amount"])}
            for row in rows
        ]
        return Response(data)

    def delete(self, request, batch_id):
        membership, batch = self.get_batch(request, batch_id, [Membership.Role.OWNER])
        with transaction.atomic():
            AuditEvent.objects.create(
                business=membership.business,
                actor=request.user,
                action=AuditEvent.Action.IMPORT_DELETED,
                target_id=str(batch.id),
                metadata={"row_count": batch.row_count, "file_sha256": batch.file_sha256},
            )
            batch.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class AnalyticsSummaryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        membership = business_membership(request.user, request.query_params.get("business_id"))
        today = timezone.localdate()
        start_date_raw = request.query_params.get("start_date")
        end_date_raw = request.query_params.get("end_date")
        try:
            if start_date_raw and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", start_date_raw):
                raise ValueError
            if end_date_raw and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", end_date_raw):
                raise ValueError
            start_date = date.fromisoformat(start_date_raw) if start_date_raw else today - timedelta(days=364)
            end_date = date.fromisoformat(end_date_raw) if end_date_raw else today
        except ValueError:
            return error_response("invalid_date_range", "Use valid dates in YYYY-MM-DD format.")
        if end_date < start_date or (end_date - start_date).days > 365:
            return error_response("invalid_date_range", "Choose an inclusive period no longer than 366 days.")

        records = TransactionRecord.objects.filter(import_batch__business=membership.business)
        import_id = request.query_params.get("import_id")
        if import_id:
            exists = ImportBatch.objects.filter(id=import_id, business=membership.business).exists()
            if not exists:
                raise NotFound("Import not found.")
            records = records.filter(import_batch_id=import_id)
        records = records.filter(transaction_date__range=(start_date, end_date))

        by_currency = records.values("import_batch__currency_code").annotate(
            total=Sum("amount"), record_count=Count("id")
        ).order_by("import_batch__currency_code")
        by_day = records.values("transaction_date", "import_batch__currency_code").annotate(
            total=Sum("amount"), record_count=Count("id")
        ).order_by("transaction_date", "import_batch__currency_code")
        top_products = records.exclude(product_name="").values(
            "product_name", "import_batch__currency_code"
        ).annotate(total=Sum("amount"), record_count=Count("id")).order_by(
            "import_batch__currency_code", "-total", "product_name"
        )[:20]
        imports = ImportBatch.objects.filter(business=membership.business)
        if import_id:
            imports = imports.filter(id=import_id)
        imports = imports.filter(records__transaction_date__range=(start_date, end_date)).distinct()

        return Response({
            "business_id": str(membership.business_id),
            "period_start": start_date.isoformat(),
            "period_end": end_date.isoformat(),
            "import_count": imports.count(),
            "record_count": records.count(),
            "aggregation_scope_note": "Sums include each mapped amount value in the selected period. Overlapping files are not reconciled and may count the same business activity more than once.",
            "amount_totals": [
                {"currency_code": row["import_batch__currency_code"], "amount_column_sum": str(row["total"] or Decimal("0")), "record_count": row["record_count"]}
                for row in by_currency
            ],
            "amounts_by_day": [
                {"date": row["transaction_date"].isoformat(), "currency_code": row["import_batch__currency_code"], "amount_column_sum": str(row["total"] or Decimal("0")), "record_count": row["record_count"]}
                for row in by_day
            ],
            "amounts_by_product": [
                {"product": row["product_name"], "currency_code": row["import_batch__currency_code"], "amount_column_sum": str(row["total"] or Decimal("0")), "record_count": row["record_count"]}
                for row in top_products
            ],
        })
