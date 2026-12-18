from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .tenancy import active_membership_for
from apps.students.models import Student

@login_required
def dashboard(request):
    membership = active_membership_for(request.user)
    org = membership.organization
    students = Student.objects.filter(organization=org, is_archived=False)
    context = {
        "organization": org,
        "membership": membership,
        "student_count": students.count(),
        "recent_students": students.order_by("-created_at")[:5],
    }
    return render(request, "organizations/dashboard.html", context)
