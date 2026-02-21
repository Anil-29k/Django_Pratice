from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN="ADMIN","Admin"
        INSTRUCTOR="INSTRUCTOR","Instructor"
        STUDENT="STUDENT","Student"

    email=models.EmailField(unique=True)
    role=models.CharField(max_length=20,choices=Role.choices,default=Role.STUDENT)