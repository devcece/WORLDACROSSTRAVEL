from django.db import models
from django.contrib.auth.models import User

class profile(models.Model):
    NATIONALITY_CHOICES = [
        ('USA', 'United States'),
        ('CAN', 'Canada'),
        ('UK', 'United Kingdom'),
        ('AUS', 'Australia'),
        ('IND', 'India'),
        ('KEN', 'Kenya'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE)   
    phone_number = models.CharField(max_length=10)
    nationality = models.CharField(max_length=100, choices=NATIONALITY_CHOICES, default='KEN')   
    passport_number = models.CharField(max_length=20, blank=True, null=True) 
    def __str__(self):
        return self.user.username