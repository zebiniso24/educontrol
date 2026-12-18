from django.contrib import messages
from django.contrib.auth import login
from django.db import transaction
from django.shortcuts import redirect, render
from .forms import RegistrationForm
from apps.organizations.forms import OrganizationRegistrationForm
from apps.organizations.models import Organization, Membership

def register(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    if request.method == "POST":
        user_form = RegistrationForm(request.POST)
        org_form = OrganizationRegistrationForm(request.POST)
        if user_form.is_valid() and org_form.is_valid():
            with transaction.atomic():
                user = user_form.save()
                organization = org_form.save()
                Membership.objects.create(user=user, organization=organization, role=Membership.Role.OWNER)
            login(request, user)
            messages.success(request, "Ta’lim markazi muvaffaqiyatli yaratildi.")
            return redirect("dashboard")
    else:
        user_form = RegistrationForm()
        org_form = OrganizationRegistrationForm()
    return render(request, "accounts/register.html", {"user_form": user_form, "org_form": org_form})
