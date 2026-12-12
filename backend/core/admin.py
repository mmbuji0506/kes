from django.contrib import admin

from .models import AuditEvent, Business, ImportBatch, Membership, TransactionRecord


@admin.register(Business)
class BusinessAdmin(admin.ModelAdmin):
    list_display = ("name", "id", "created_at")
    search_fields = ("name", "id")


@admin.register(Membership)
class MembershipAdmin(admin.ModelAdmin):
    list_display = ("business", "user", "role", "created_at")
    list_filter = ("role",)


@admin.register(ImportBatch)
class ImportBatchAdmin(admin.ModelAdmin):
    list_display = ("original_filename", "business", "row_count", "created_at")
    readonly_fields = ("file_sha256", "row_count", "duplicate_row_count", "blank_row_count", "created_at")


@admin.register(TransactionRecord)
class TransactionRecordAdmin(admin.ModelAdmin):
    list_display = ("transaction_date", "product_name", "amount", "import_batch")
    list_filter = ("transaction_date",)
    search_fields = ("product_name", "branch_name")


@admin.register(AuditEvent)
class AuditEventAdmin(admin.ModelAdmin):
    list_display = ("action", "business", "actor", "target_id", "created_at")
    readonly_fields = ("business", "actor", "action", "target_id", "metadata", "created_at")
