from django.urls import path
from . import views

urlpatterns = [
    path("", views.property_list, name="property_list"),
    path("property/<int:pk>/", views.property_detail, name="property_detail"),
    path("add/", views.add_property, name="add_property"),
    path("edit/<int:pk>/", views.edit_property, name="edit_property"),
    path("delete/<int:pk>/", views.delete_property, name="delete_property"),
    path("my-properties/", views.my_properties, name="my_properties"),
    path("dealer-profile/", views.dealer_profile_view, name="dealer_profile"),
    path("signup/", views.signup_view, name="signup"),
]