from rest_framework.exceptions import NotFound, PermissionDenied

from .models import Membership


def business_membership(user, business_id, allowed_roles=None):
    if not business_id:
        raise NotFound("Business not found.")
    membership = (
        Membership.objects.select_related("business")
        .filter(user=user, business_id=business_id)
        .first()
    )
    if membership is None:
        raise NotFound("Business not found.")
    if allowed_roles and membership.role not in allowed_roles:
        raise PermissionDenied("Your business role does not allow this action.")
    return membership
