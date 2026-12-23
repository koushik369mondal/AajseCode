from django.shortcuts import get_object_or_404, render
from .models import News


def home(request):
    all_news = News.objects.select_related("author").order_by("-created_at")
    return render(request, "home.html", {"news": all_news, "len": all_news.count()})


def detail(request, pk):
    news_item = get_object_or_404(News, pk=pk)
    return render(request, "detail.html", {"news": news_item})


detail_news = detail
