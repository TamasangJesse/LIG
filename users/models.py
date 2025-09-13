from django.db import models

# Create your models here.
# users/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

#class User(AbstractUser):
   # ROLE_CHOICES = (
        #('guest', 'Guest'),
        #('user', 'Registered User'),
        #('expert', 'Legal Expert'),
        #('admin', 'Admin'),
        #('lawyer', 'Lawyer'),
    #)
    #role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user')

    #def is_expert(self):
        #return self.role == 'expert'

class User(AbstractUser):
    # Add extra fields if you want (optional)
    # example: phone_number = models.CharField(max_length=20, blank=True, null=True)
    pass