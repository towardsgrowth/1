from django.db import models
from django.contrib.auth.models import AbstractUser
from django.db import models

class Course(models.Model):
    title = models.CharField()
    description = models.TextField()
    price  = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.title

class Instructor(models.Model):
    full_name = models.CharField(max_length=100)
    email  = models.EmailField()
    phone = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    joined_data  = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.full_name
# ------------------------------------------------User---------------------------------------------------------

class User(AbstractUser):
    image = models.ImageField(upload_to='profile_images/', blank=True, null=True)
    bio = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.username




