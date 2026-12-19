from django.shortcuts import render
from django.http import HttpResponse
from .models import News

# Create your views here.
def home(request):
    all_news = News.objects.all()
    return HttpResponse(all_news[0].title)