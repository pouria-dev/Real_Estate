# accounts/views.py

from django.contrib.auth import login
from django.shortcuts import redirect
from django.views.generic import FormView
from .forms import LoginForm, RegisterForm,PropertyForm
from Index.models import Property
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView
from django.views import View
from django.contrib.auth import logout

class LoginView(FormView):
    template_name = 'login.html'
    form_class = LoginForm

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect(reverse_lazy("user:dashboard"))
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        login(self.request, form.get_user())
        
        return redirect(reverse_lazy("user:dashboard"))

    def form_invalid(self, form):
        return self.render_to_response(self.get_context_data(form=form))


class RegisterView(FormView):
    template_name = 'register.html'
    form_class = RegisterForm

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("user:dashboard")
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return redirect("user:dashboard")
    
    
class LogoutUserView(View):
    
    def get(self,request):
        logout(request) 
        return redirect(reverse_lazy("index:home"))
        

class DashboardView(LoginRequiredMixin,TemplateView):
    template_name = "dashboard.html"
    login_url = 'user:login'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user

        my_listings = Property.objects.filter(owner=user).order_by('-created_at')
        context['my_listings'] = my_listings
        context['my_listings_count'] = my_listings.count()

        return context

class CreatePropertyView(LoginRequiredMixin,FormView):
    template_name = "createproperty.html"
    form_class = PropertyForm
    
    success_url = reverse_lazy("user:dashboard")
    
    def form_valid(self, form):
        form.save()
        return super().form_valid(form)
    