from django.shortcuts import render , get_object_or_404
from django.views.generic import ListView , DetailView
from .models import Property
from django.views.generic.base import TemplateView
from Account.models import MyUser

class HomeView(TemplateView):
    template_name = "index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["properties"] = Property.objects.filter(suggestion=True)
        return context

class DetailPropertyView(DetailView): 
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




class PropertyListView(ListView):
    model = Property
    template_name = "listproperties.html"
    context_object_name = "properties"
    paginate_by = 9

    def get_queryset(self):
        queryset = Property.objects.all().order_by('-created_at')

        # searching filter
        q = self.request.GET.get('q')
        if q:
            queryset = queryset.filter(name__icontains=q) | \
                       queryset.filter(city__icontains=q)

        # selling filter
        property_type = self.request.GET.get('type')
        if property_type:
            queryset = queryset.filter(property_type=property_type)

        # price filter
        min_price = self.request.GET.get('min_price')
        max_price = self.request.GET.get('max_price')
        if min_price:
            queryset = queryset.filter(price__gte=min_price)
        if max_price:
            queryset = queryset.filter(price__lte=max_price)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['q'] = self.request.GET.get('q', '')
        context['type'] = self.request.GET.get('type', '')
        context['min_price'] = self.request.GET.get('min_price', '')
        context['max_price'] = self.request.GET.get('max_price', '')
        return context
