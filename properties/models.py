from django.db import models
from django.contrib.auth.models import User


class DealerProfile(models.Model):
    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name='dealer_profile'
    )
    full_name = models.CharField(max_length=150)
    agency_name = models.CharField(max_length=150, blank=True)
    phone_number = models.CharField(max_length=20)
    whatsapp_number = models.CharField(max_length=20, blank=True)
    working_areas = models.CharField(
        max_length=250,
        blank=True,
        help_text="Example: G-9, F-11, Ghauri Town, Bahria Town"
    )
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"{self.full_name} ({self.agency_name or 'Independent Dealer'})"


class Property(models.Model):
    PURPOSE_CHOICES = [
        ("sale", "For Sale"),
        ("rent", "For Rent"),
    ]

    PROPERTY_TYPE_CHOICES = [
        ("house", "House"),
        ("plot", "Plot"),
        ("apartment", "Apartment / Flat"),
        ("commercial", "Commercial"),
    ]

    STATUS_CHOICES = [
        ("available", "Available"),
        ("hot", "Hot Deal"),
        ("sold", "Sold / Rented"),
    ]

    owner = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='properties'
    )
    title = models.CharField(max_length=200)
    property_type = models.CharField(
        max_length=20, choices=PROPERTY_TYPE_CHOICES, default='house'
    )
    purpose = models.CharField(
        max_length=10, choices=PURPOSE_CHOICES, default="sale"
    )
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default="available"
    )
    area_size = models.CharField(
        max_length=50, blank=True, help_text="Example: 5 Marla, 10 Marla, 1 Kanal"
    )
    price = models.DecimalField(max_digits=14, decimal_places=2)

    # Location system
    city = models.CharField(max_length=100)
    sector_or_society = models.CharField(max_length=150)
    address = models.TextField(blank=True)

    # Image & Contact
    image = models.ImageField(
        upload_to='property_images/', blank=True, null=True
    )
    contact_phone = models.CharField(max_length=20)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"{self.title} - {self.city} (User ID: {self.owner.id})"