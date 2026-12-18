from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Organization, Membership
from apps.students.models import Student

User = get_user_model()

class TenantIsolationTests(TestCase):
    def setUp(self):
        self.a = User.objects.create_user(username="usera", password="StrongPass123!")
        self.b = User.objects.create_user(username="userb", password="StrongPass123!")
        self.org_a = Organization.objects.create(name="Markaz A")
        self.org_b = Organization.objects.create(name="Markaz B")
        Membership.objects.create(user=self.a, organization=self.org_a, role="owner")
        Membership.objects.create(user=self.b, organization=self.org_b, role="owner")
        Student.objects.create(organization=self.org_a, first_name="Ali", last_name="A")
        Student.objects.create(organization=self.org_b, first_name="Vali", last_name="B")

    def test_dashboard_only_counts_current_tenant(self):
        client = Client()
        client.login(username="usera", password="StrongPass123!")
        response = client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["student_count"], 1)
        self.assertContains(response, "Ali")
        self.assertNotContains(response, "Vali")

    def test_user_without_membership_is_denied(self):
        user = User.objects.create_user(username="outsider", password="StrongPass123!")
        client = Client()
        client.login(username="outsider", password="StrongPass123!")
        response = client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 403)
