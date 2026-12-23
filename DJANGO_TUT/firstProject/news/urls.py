from django.urls import path
from .views import detail, home

urlpatterns = [
    path("", home, name="home"),
    path("<int:pk>/", detail, name="detail"),
    path("detail/<int:pk>/", detail, name="detail_news"),
]
