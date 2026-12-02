from django.db import models
from django.contrib.auth.models import User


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

  owner = models.ForeignKey(
      User, on_delete=models.CASCADE, related_name="properties"
  )
  title = models.CharField(max_length=200)
  property_type = models.CharField(
      max_length=20, choices=PROPERTY_TYPE_CHOICES, default="house"
  )
  purpose = models.CharField(
      max_length=10, choices=PURPOSE_CHOICES, default="sale"
  )
  price = models.DecimalField(max_digits=14, decimal_places=2)

  # Location system
  city = models.CharField(max_length=100)
  sector_or_society = models.CharField(max_length=150)
  address = models.TextField(blank=True)

  # Image & Contact
  image = models.ImageField(
      upload_to="property_images/", blank=True, null=True
  )
  contact_phone = models.CharField(max_length=20)
  description = models.TextField(blank=True)
  created_at = models.DateTimeField(auto_now_add=True)

  def _str_(self):
    return f"{self.title} - {self.city} (User ID: {self.owner.id})"