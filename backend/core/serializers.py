from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers

from .models import Business, ImportBatch, Membership

User = get_user_model()


class RegistrationSerializer(serializers.Serializer):
    # The default Django user model uses a 150-character username field; this
    # pilot uses the normalized email address as that username.
    email = serializers.EmailField(max_length=150)
    password = serializers.CharField(write_only=True, trim_whitespace=False, max_length=128)
    business_name = serializers.CharField(max_length=160, trim_whitespace=True)

    def validate_password(self, value):
        try:
            validate_password(value)
        except DjangoValidationError as exc:
            raise serializers.ValidationError(list(exc.messages)) from exc
        return value

    def validate_business_name(self, value):
        value = value.strip()
        if not value:
            raise serializers.ValidationError("Business name is required.")
        return value

    def validate_email(self, value):
        normalized = value.strip().lower()
        if User.objects.filter(username=normalized).exists():
            raise serializers.ValidationError("Could not create an account with these details.")
        return normalized


class BusinessSerializer(serializers.ModelSerializer):
    role = serializers.CharField(source="membership_role", read_only=True)

    class Meta:
        model = Business
        fields = ["id", "name", "created_at"]


class MembershipSerializer(serializers.ModelSerializer):
    business = BusinessSerializer(read_only=True)

    class Meta:
        model = Membership
        fields = ["role", "business"]


class ImportBatchSerializer(serializers.ModelSerializer):
    created_by_email = serializers.EmailField(source="created_by.email", read_only=True)

    class Meta:
        model = ImportBatch
        fields = [
            "id", "original_filename", "field_mapping", "currency_code", "row_count",
            "duplicate_row_count", "blank_row_count", "created_at", "created_by_email",
        ]
