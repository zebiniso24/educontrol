from django.contrib.auth.models import AbstractUser
class User(AbstractUser):
    # Email remains optional at this stage; configure verification before production.
    pass
