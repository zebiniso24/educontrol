from .models import Student

def students_for_organization(organization):
    return Student.objects.filter(organization=organization, is_archived=False)
