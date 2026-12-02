from django import forms
from .models import Property


class PropertyForm(forms.ModelForm):
    class Meta:
        model = Property
        fields = [
            "title",
            "property_type",
            "purpose",
            "status",
            "area_size",
            "price",
            "city",
            "sector_or_society",
            "address",
            "image",
            "contact_phone",
            "description",
        ]