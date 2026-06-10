from django.shortcuts import render
from django.views.generic import ListView
from .models import Property

class HomeView(ListView):
    model = Property
    template_name = "index.html"
    context_object_name = "properties"
