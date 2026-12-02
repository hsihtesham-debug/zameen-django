from django import forms
from .models import Property


class PropertyForm(forms.ModelForm):

  class Meta:
    model = Property
    fields = [
        "title",
        "property_type",
        "purpose",
        "price",
        "city",
        "sector_or_society",
        "address",
        "image",
        "contact_phone",
        "description",
    ]