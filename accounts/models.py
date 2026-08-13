from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class Account(AbstractUser):
    phone_no=models.CharField(max_length=20)
    address=models.CharField(max_length=2000)

    def __str__(self):
        return self.username

