from django.urls import path
from .views import HomeView, DetailPropertyView , PropertyListView

app_name = "index"
urlpatterns = [
    path('' , HomeView.as_view() , name = "home"),
    path('detail/<int:pk>' , DetailPropertyView.as_view() , name="property"),
    path("list_properies",PropertyListView.as_view() , name="properties")
]
