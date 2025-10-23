from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    USER_TYPES = [
        ('citizen', 'Citizen'),
        ('staff', 'Staff'),
        ('admin', 'Administrator'),
    ]
    
    user_type = models.CharField(max_length=20, choices=USER_TYPES, default='citizen')
    phone_number = models.CharField(max_length=20, blank=True)
    department = models.ForeignKey('reports.Department', on_delete=models.SET_NULL, null=True, blank=True)
    notifications_enabled = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.username} ({self.get_user_type_display()})"