import json
from datetime import date
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from rest_framework.test import APIClient, APITestCase

from .models import AuditEvent, Business, ImportBatch, Membership, TransactionRecord

User = get_user_model()


def make_user(email, password="correct-horse-battery-staple"):
    return User.objects.create_user(username=email, email=email, password=password)


def csv_file(name="sales.csv", content=None):
    if content is None:
        content = "date,amount,quantity,product,branch\n2026-01-01,12.50,2,Tea,Central\n2026-01-02,8.00,1,Coffee,Central\n"
    return SimpleUploadedFile(name, content.encode("utf-8"), content_type="text/csv")


class AuthenticationTests(APITestCase):
    def test_registration_creates_owner_business_and_session(self):
        response = self.client.post(
            "/api/auth/register/",
            {"email": "Owner@Example.co.tz", "password": "A-long-unique-passphrase-482!", "business_name": "Kijani Shop"},
            format="json",
        )
        self.assertEqual(response.status_code, 201, response.data)
        self.assertTrue(self.client.session.get("_auth_user_id"))
        self.assertEqual(User.objects.filter(email="owner@example.co.tz").count(), 1)
        membership = Membership.objects.select_related("business").get(user__email="owner@example.co.tz")
        self.assertEqual(membership.role, Membership.Role.OWNER)
        self.assertEqual(membership.business.name, "Kijani Shop")

    def test_registration_rejects_weak_password(self):
        response = self.client.post(
            "/api/auth/register/",
            {"email": "owner@example.com", "password": "password", "business_name": "Shop"},
            format="json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertEqual(User.objects.count(), 0)

    def test_session_write_requires_csrf_token(self):
        client = APIClient(enforce_csrf_checks=True)
        client.get("/api/auth/csrf/")
        response = client.post(
            "/api/auth/register/",
            {"email": "owner@example.com", "password": "A-long-unique-passphrase-482!", "business_name": "Shop"},
            format="json",
        )
        self.assertEqual(response.status_code, 403)

    def test_logout_requires_login(self):
        response = self.client.post("/api/auth/logout/", {}, format="json")
        self.assertIn(response.status_code, (401, 403))


class CsvImportTests(APITestCase):
    def setUp(self):
        self.owner = make_user("owner@example.com")
        self.business = Business.objects.create(name="Kijani Shop")
        Membership.objects.create(business=self.business, user=self.owner, role=Membership.Role.OWNER)
        self.client.force_authenticate(self.owner)
        self.mapping = {"date": "date", "amount": "amount", "quantity": "quantity", "product": "product", "branch": "branch"}

    def post_import(self, file=None, mapping=None, **extra):
        payload = {
            "business_id": str(self.business.id),
            "file": file or csv_file(),
            "mapping": json.dumps(mapping or self.mapping),
            "currency_code": "TZS",
            "data_authorized": "true",
        }
        payload.update(extra)
        return self.client.post("/api/imports/", payload, format="multipart")

    def test_preview_returns_header_and_sample_without_persisting_file(self):
        response = self.client.post(
            "/api/imports/preview/",
            {"business_id": str(self.business.id), "file": csv_file(), "data_authorized": "true"},
            format="multipart",
        )
        self.assertEqual(response.status_code, 200, response.data)
        self.assertEqual(response.data["headers"], ["date", "amount", "quantity", "product", "branch"])
        self.assertEqual(response.data["row_count"], 2)
        self.assertEqual(ImportBatch.objects.count(), 0)

    def test_preview_requires_data_authorization_confirmation(self):
        response = self.client.post(
            "/api/imports/preview/",
            {"business_id": str(self.business.id), "file": csv_file()},
            format="multipart",
        )
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.data["error"]["code"], "data_authorization_required")

    def test_preview_rejects_unsupported_extension(self):
        response = self.client.post(
            "/api/imports/preview/",
            {"business_id": str(self.business.id), "file": csv_file("records.xlsx"), "data_authorized": "true"},
            format="multipart",
        )
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.data["error"]["code"], "unsupported_file")

    def test_import_requires_data_authorization_confirmation(self):
        response = self.post_import(data_authorized="false")
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.data["error"]["code"], "data_authorization_required")
        self.assertEqual(ImportBatch.objects.count(), 0)

    def test_invalid_row_aborts_entire_import(self):
        content = "date,amount\n2026-01-01,10\nnot-a-date,20\n"
        response = self.post_import(file=csv_file(content=content), mapping={"date": "date", "amount": "amount"})
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.data["error"]["code"], "row_validation_failed")
        self.assertEqual(ImportBatch.objects.count(), 0)
        self.assertEqual(TransactionRecord.objects.count(), 0)

    def test_date_must_use_iso_calendar_format(self):
        response = self.post_import(
            file=csv_file(content="date,amount\n20260101,10\n"),
            mapping={"date": "date", "amount": "amount"},
        )
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.data["error"]["code"], "row_validation_failed")
        self.assertEqual(ImportBatch.objects.count(), 0)

    def test_decimal_precision_is_bounded_before_persistence(self):
        response = self.post_import(
            file=csv_file(content="date,amount\n2026-01-01,12345678901234567\n"),
            mapping={"date": "date", "amount": "amount"},
        )
        self.assertEqual(response.status_code, 400)
        self.assertEqual(TransactionRecord.objects.count(), 0)

    def test_duplicate_rows_require_confirmation_and_are_preserved(self):
        content = "date,amount\n2026-01-01,10.00\n2026-01-01,10.00\n"
        response = self.post_import(file=csv_file(content=content), mapping={"date": "date", "amount": "amount"})
        self.assertEqual(response.status_code, 409)
        self.assertEqual(response.data["error"]["code"], "duplicate_rows_confirmation_required")
        self.assertEqual(ImportBatch.objects.count(), 0)

        response = self.post_import(
            file=csv_file(content=content),
            mapping={"date": "date", "amount": "amount"},
            confirm_duplicates="true",
        )
        self.assertEqual(response.status_code, 201, response.data)
        self.assertEqual(response.data["row_count"], 2)
        self.assertEqual(response.data["duplicate_row_count"], 1)
        self.assertEqual(
            ImportBatch.objects.get(id=response.data["id"]).field_mapping,
            {"date": "date", "amount": "amount"},
        )
        self.assertEqual(TransactionRecord.objects.count(), 2)

    def test_exact_file_cannot_be_imported_twice(self):
        self.assertEqual(self.post_import().status_code, 201)
        response = self.post_import()
        self.assertEqual(response.status_code, 409)
        self.assertEqual(response.data["error"]["code"], "file_already_imported")
        self.assertEqual(ImportBatch.objects.count(), 1)

    def test_amount_summary_is_currency_grouped_and_not_a_profit_metric(self):
        response = self.post_import()
        self.assertEqual(response.status_code, 201, response.data)
        summary = self.client.get("/api/analytics/summary/", {"business_id": str(self.business.id)})
        self.assertEqual(summary.status_code, 200, summary.data)
        self.assertEqual(len(summary.data["amount_totals"]), 1)
        total = summary.data["amount_totals"][0]
        self.assertEqual(total["currency_code"], "TZS")
        self.assertEqual(Decimal(total["amount_column_sum"]), Decimal("20.5000"))
        self.assertEqual(total["record_count"], 2)
        self.assertNotIn("profit", str(summary.data).lower())
        self.assertIn("Overlapping files are not reconciled", summary.data["aggregation_scope_note"])
        self.assertEqual(summary.data["amounts_by_day"][0]["date"], "2026-01-01")

    def test_import_list_uses_limit_offset_pagination(self):
        first = csv_file("first.csv", "date,amount\n2026-01-01,10\n")
        second = csv_file("second.csv", "date,amount\n2026-01-02,11\n")
        self.assertEqual(self.post_import(file=first, mapping={"date": "date", "amount": "amount"}).status_code, 201)
        self.assertEqual(self.post_import(file=second, mapping={"date": "date", "amount": "amount"}).status_code, 201)

        first_page = self.client.get("/api/imports/", {"business_id": str(self.business.id), "limit": 1})
        self.assertEqual(first_page.status_code, 200)
        self.assertEqual(first_page.data["count"], 2)
        self.assertEqual(len(first_page.data["results"]), 1)
        self.assertIsNotNone(first_page.data["next"])
        self.assertIsNone(first_page.data["previous"])

        second_page = self.client.get("/api/imports/", {"business_id": str(self.business.id), "limit": 1, "offset": 1})
        self.assertEqual(len(second_page.data["results"]), 1)
        self.assertIsNotNone(second_page.data["previous"])

    def test_summary_filters_records_to_an_explicit_date_period(self):
        response = self.post_import()
        self.assertEqual(response.status_code, 201, response.data)
        summary = self.client.get("/api/analytics/summary/", {
            "business_id": str(self.business.id),
            "start_date": "2026-01-01",
            "end_date": "2026-01-01",
        })
        self.assertEqual(summary.status_code, 200, summary.data)
        self.assertEqual(summary.data["period_start"], "2026-01-01")
        self.assertEqual(summary.data["record_count"], 1)
        self.assertEqual(Decimal(summary.data["amount_totals"][0]["amount_column_sum"]), Decimal("12.5"))

    def test_summary_rejects_invalid_or_unbounded_date_period(self):
        invalid_date = self.client.get("/api/analytics/summary/", {
            "business_id": str(self.business.id), "start_date": "20260101",
        })
        self.assertEqual(invalid_date.status_code, 400)
        self.assertEqual(invalid_date.data["error"]["code"], "invalid_date_range")

        too_wide = self.client.get("/api/analytics/summary/", {
            "business_id": str(self.business.id),
            "start_date": "2024-01-01",
            "end_date": "2026-01-01",
        })
        self.assertEqual(too_wide.status_code, 400)

    def test_business_records_are_not_visible_across_tenants(self):
        self.post_import()
        other_user = make_user("other@example.com")
        other_business = Business.objects.create(name="Other Shop")
        Membership.objects.create(business=other_business, user=other_user, role=Membership.Role.OWNER)
        self.client.force_authenticate(other_user)
        response = self.client.get("/api/imports/", {"business_id": str(self.business.id)})
        self.assertEqual(response.status_code, 404)
        summary = self.client.get("/api/analytics/summary/", {"business_id": str(self.business.id)})
        self.assertEqual(summary.status_code, 404)

    def test_viewer_cannot_import_or_delete(self):
        viewer = make_user("viewer@example.com")
        Membership.objects.create(business=self.business, user=viewer, role=Membership.Role.VIEWER)
        self.client.force_authenticate(viewer)
        response = self.post_import()
        self.assertEqual(response.status_code, 403)

        self.client.force_authenticate(self.owner)
        batch = ImportBatch.objects.create(
            business=self.business,
            created_by=self.owner,
            original_filename="data.csv",
            file_sha256="f" * 64,
        )
        self.client.force_authenticate(viewer)
        response = self.client.delete(f"/api/imports/{batch.id}/?business_id={self.business.id}")
        self.assertEqual(response.status_code, 403)
        self.assertTrue(ImportBatch.objects.filter(id=batch.id).exists())

    def test_owner_delete_writes_audit_event_and_deletes_rows(self):
        response = self.post_import()
        self.assertEqual(response.status_code, 201, response.data)
        batch_id = response.data["id"]
        delete_response = self.client.delete(f"/api/imports/{batch_id}/?business_id={self.business.id}")
        self.assertEqual(delete_response.status_code, 204)
        self.assertFalse(ImportBatch.objects.filter(id=batch_id).exists())
        self.assertEqual(TransactionRecord.objects.count(), 0)
        self.assertTrue(AuditEvent.objects.filter(action=AuditEvent.Action.IMPORT_DELETED, target_id=batch_id).exists())

    def test_owner_cannot_read_another_business_import_even_with_import_id(self):
        other_owner = make_user("other-owner@example.com")
        other_business = Business.objects.create(name="Other business")
        Membership.objects.create(business=other_business, user=other_owner, role=Membership.Role.OWNER)
        other_batch = ImportBatch.objects.create(
            business=other_business,
            created_by=other_owner,
            original_filename="other.csv",
            file_sha256="e" * 64,
        )
        response = self.client.get(f"/api/imports/{other_batch.id}/?business_id={self.business.id}")
        self.assertEqual(response.status_code, 404)

