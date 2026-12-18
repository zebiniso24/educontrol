from django.contrib import admin
from .models import Student
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "organization", "status", "is_archived")
    list_filter = ("organization", "status", "is_archived")
    search_fields = ("first_name", "last_name", "phone")
