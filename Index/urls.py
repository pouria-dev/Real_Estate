from django.urls import path
from .views import HomeView, DetailProperty

app_name = "index"
urlpatterns = [
    path('' , HomeView.as_view() , name = "home"),
    path('detail/<int:pk>' , DetailProperty.as_view() , name="detial")
]
