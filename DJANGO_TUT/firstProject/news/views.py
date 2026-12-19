from django.shortcuts import render
from .models import News

# Create your views here.
def home(request):
    all_news = News.objects.all()
    return render(request, "home.html", {"news": all_news, "len": len(all_news)}) 