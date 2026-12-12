import uuid

from django.conf import settings
from django.db import models


class Business(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=160)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name", "id"]

    def __str__(self) -> str:
        return self.name


class Membership(models.Model):
    class Role(models.TextChoices):
        OWNER = "owner", "Owner"
        ANALYST = "analyst", "Analyst"
        VIEWER = "viewer", "Viewer"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    business = models.ForeignKey(Business, on_delete=models.CASCADE, related_name="memberships")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="business_memberships")
    role = models.CharField(max_length=16, choices=Role.choices, default=Role.VIEWER)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["business", "user"], name="uniq_business_user_membership")]
        indexes = [models.Index(fields=["user", "business"])]


class ImportBatch(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    business = models.ForeignKey(Business, on_delete=models.CASCADE, related_name="imports")
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="business_imports")
    original_filename = models.CharField(max_length=255)
    file_sha256 = models.CharField(max_length=64)
    field_mapping = models.JSONField(default=dict)
    currency_code = models.CharField(max_length=3, default="TZS")
    row_count = models.PositiveIntegerField(default=0)
    duplicate_row_count = models.PositiveIntegerField(default=0)
    blank_row_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        constraints = [models.UniqueConstraint(fields=["business", "file_sha256"], name="uniq_business_import_digest")]
        indexes = [models.Index(fields=["business", "-created_at"])]


class TransactionRecord(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    import_batch = models.ForeignKey(ImportBatch, on_delete=models.CASCADE, related_name="records")
    source_row_number = models.PositiveIntegerField()
    transaction_date = models.DateField()
    product_name = models.CharField(max_length=160, blank=True)
    quantity = models.DecimalField(max_digits=20, decimal_places=4, null=True, blank=True)
    amount = models.DecimalField(max_digits=20, decimal_places=4)
    branch_name = models.CharField(max_length=160, blank=True)

    class Meta:
        ordering = ["transaction_date", "source_row_number"]
        indexes = [
            models.Index(fields=["import_batch", "transaction_date"]),
            models.Index(fields=["product_name"]),
        ]


class AuditEvent(models.Model):
    class Action(models.TextChoices):
        IMPORT_CREATED = "import_created", "Import created"
        IMPORT_DELETED = "import_deleted", "Import deleted"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    business = models.ForeignKey(Business, on_delete=models.CASCADE, related_name="audit_events")
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL)
    action = models.CharField(max_length=32, choices=Action.choices)
    target_id = models.CharField(max_length=36)
    metadata = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [models.Index(fields=["business", "-created_at"])]
