from django.db import models
from django.contrib.auth.models import AbstractUser


class Author(AbstractUser):
    name = models.CharField(max_length=150, blank=True)
    subtitle = models.CharField(max_length=255, blank=True)
    biography = models.TextField(max_length=2000, blank=True)
    image = models.ImageField(upload_to="authors/", blank=True, null=True)

    def __str__(self):
        return self.name or self.username
