from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class Author(AbstractUser):
    image = models.ImageField(upload_to="authors/", blank=True, null=True)
    name = models.CharField(max_length=150, blank=True)
    bio = models.TextField(max_length=2000)
