from django.core.exceptions import PermissionDenied
from .models import Membership

def active_membership_for(user):
    if not user.is_authenticated:
        raise PermissionDenied("Tizimga kiring.")
    membership = (Membership.objects.select_related("organization")
                  .filter(user=user, is_active=True, organization__is_active=True)
                  .order_by("created_at").first())
    if membership is None:
        raise PermissionDenied("Faol ta’lim markazi a’zoligi topilmadi.")
    return membership

def organization_for(user):
    return active_membership_for(user).organization
