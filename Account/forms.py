from django import forms
from .models import MyUser
from django.contrib.auth import authenticate
from Index.models import Property

class RegisterForm(forms.ModelForm):
    password1 = forms.CharField(widget=forms.PasswordInput, label="رمز عبور")
    password2 = forms.CharField(widget=forms.PasswordInput, label="تکرار رمز عبور")

    class Meta:
        model = MyUser
        fields = ["phone_number", "full_name", "role", "avatar"]

    def clean(self):
        cleaned_data = super().clean()
        p1 = cleaned_data.get("password1")
        p2 = cleaned_data.get("password2")

        if p1 and p2 and p1 != p2:
            raise forms.ValidationError("رمز عبور یکسان نیست")

        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password1"])

        if commit:
            user.save()

        return user
    
    
class LoginForm(forms.Form):
    phone_number = forms.CharField(max_length=11)
    password = forms.CharField(widget=forms.PasswordInput)

    def clean(self):
        cleaned_data = super().clean()
        phone = cleaned_data.get("phone_number")
        password = cleaned_data.get("password")

        if phone and password:
            self.user = authenticate(
                phone_number=phone,
                password=password
            )

            if self.user is None:
                raise forms.ValidationError("شماره یا رمز اشتباه است")

        return cleaned_data

    def get_user(self):
        return getattr(self, "user", None)
    
    
class PropertyForm(forms.ModelForm):
    class Meta:
        model = Property
        fields = ("name","area" , "description", "image" , "city" ,"price")
        
    