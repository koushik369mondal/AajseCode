from django.contrib import admin
from .models import News, Page


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "created_at", "updated_time")
    search_fields = ("title", "content")
admin.site.register(Page)