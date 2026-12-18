from django.contrib import admin
from django.urls import include, path
from apps.organizations.views import dashboard

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("apps.accounts.urls")),
    path("", dashboard, name="dashboard"),
]
