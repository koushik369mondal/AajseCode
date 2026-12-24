from django.conf import settings
from django.db import models


class News(models.Model):
    title = models.CharField(max_length=200)
    banner = models.ImageField(upload_to="news/banner", blank=True, null=True)
    content = models.TextField(max_length=2000)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_time = models.DateTimeField(auto_now=True)
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="news",
        null=True,
        blank=True,
    )

    class Meta:
        verbose_name_plural = "News"

    def __str__(self):
        return self.title

class Page(models.Model):
    url = models.CharField(max_length=2000)
    views = models.IntegerField(default=0)

    def __str__(self):
        return self.url