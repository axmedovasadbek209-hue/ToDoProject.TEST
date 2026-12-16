from django.db import models
# Create your models here.



class User(models.Model):
    username = models.CharField(max_length=15, unique=True)
    fullname = models.CharField(max_length=30)
    email = models.EmailField(max_length=30, unique=True)
    password = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.fullname


class EmailOTP(models.Model):
    email = models.EmailField(max_length=123)
    otp = models.CharField(max_length=6)
