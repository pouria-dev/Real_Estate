from django.shortcuts import render , get_object_or_404
from django.views.generic import ListView , DetailView
from .models import Property

class HomeView(ListView):
    model = Property
    template_name = "index.html"
    context_object_name = "properties"



class DetailProperty(DetailView): 
    model = Property
    template_name = "detailproperty.html"
    context_object_name = "property"
    
    def get_object(self, **kwargs):
        return get_object_or_404(Property , pk=self.kwargs['pk'])    
    
    def get_context_data(self, **kwargs):
        context =  super().get_context_data(**kwargs)
    
        context["related_properties"] =  Property.objects.filter(
                city = self.object.city
        ).exclude(id=self.object.id)[:3]
        return context
         
