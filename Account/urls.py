from django.urls import path
from .views import LoginView , RegisterView , LogoutUserView,DashboardView , CreatePropertyView 


app_name = "user"


urlpatterns = [
    
    path("login/" , 
         LoginView.as_view(),
         name="login"),
    
    path("register/" , 
         RegisterView.as_view() ,
         name= "register"),
    
    path("logout/",
         LogoutUserView.as_view(),
         name="logout"),

    path("dashboard/" ,
         DashboardView.as_view(),
         name="dashboard"),
    
    
    path("create/" , 
         CreatePropertyView.as_view(), 
         name="property_create"),

]  
