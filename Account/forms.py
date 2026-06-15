from django import forms
from Index.models import Property

class PropertyForm(forms.ModelForm):
    class Meta:
        model = Property
        fields = [
            "name",
            "area",
            "description",
            "image",
            "city",
            "price",
        ]