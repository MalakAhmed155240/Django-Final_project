from django.db import models

# Create your models here.

class Student(models.Model):
    Full_name = models.CharField(max_length=255)
    email = models.EmailField()
    phone_number = models.CharField(max_length=20)
    major = models.CharField(max_length=100)
    date_added = models.DateTimeField(auto_now_add=True)
