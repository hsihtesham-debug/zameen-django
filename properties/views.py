from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PropertyForm
from .models import DealerProfile, Property


def property_list(request):
  properties = Property.objects.select_related(
      "owner", "owner__dealer_profile"
  ).order_by("-created_at")

  city = request.GET.get("city", "").strip()
  sector = request.GET.get("sector", "").strip()
  user_id = request.GET.get("user_id", "").strip()

  if city:
    properties = properties.filter(city__icontains=city)
  if sector:
    properties = properties.filter(sector_or_society__icontains=sector)
  if user_id.isdigit():
    properties = properties.filter(owner__id=int(user_id))

  context = {
      "properties": properties,
      "city": city,
      "sector": sector,
      "user_id": user_id,
  }
  return render(request, "properties/list.html", context)


def property_detail(request, pk):
  prop = get_object_or_404(
      Property.objects.select_related("owner", "owner__dealer_profile"), pk=pk
  )
  dealer_profile = getattr(prop.owner, "dealer_profile", None)
  return render(
      request,
      "properties/detail.html",
      {"prop": prop, "dealer_profile": dealer_profile},
  )


@login_required
def add_property(request):
  if request.method == "POST":
    form = PropertyForm(request.POST, request.FILES)
    if form.is_valid():
      prop = form.save(commit=False)
      prop.owner = request.user
      if not prop.contact_phone and hasattr(request.user, "dealer_profile"):
        prop.contact_phone = request.user.dealer_profile.phone_number
      prop.save()
      messages.success(request, "Property successfully add ho gayi hai.")
      return redirect("property_list")
  else:
    initial_data = {}
    if hasattr(request.user, "dealer_profile"):
      initial_data["contact_phone"] = request.user.dealer_profile.phone_number
      initial_data["city"] = request.user.dealer_profile.working_areas.split(",")[
          0
      ].strip()
    form = PropertyForm(initial=initial_data)
  return render(
      request,
      "properties/form.html",
      {"form": form, "heading": "Add New Property"},
  )


@login_required
def edit_property(request, pk):
  prop = get_object_or_404(Property, pk=pk, owner=request.user)
  if request.method == "POST":
    form = PropertyForm(request.POST, request.FILES, instance=prop)
    if form.is_valid():
      form.save()
      messages.success(request, "Property update ho gayi hai.")
      return redirect("property_detail", pk=prop.pk)
  else:
    form = PropertyForm(instance=prop)
  return render(
      request, "properties/form.html", {"form": form, "heading": "Edit Property"}
  )


@login_required
def delete_property(request, pk):
  prop = get_object_or_404(Property, pk=pk, owner=request.user)
  if request.method == "POST":
    prop.delete()
    messages.success(request, "Property delete ho gayi hai.")
    return redirect("property_list")
  return render(request, "properties/delete_confirm.html", {"prop": prop})


@login_required
def my_properties(request):
  properties = Property.objects.filter(owner=request.user).order_by(
      "-created_at"
  )
  dealer_profile = DealerProfile.objects.filter(user=request.user).first()
  return render(
      request,
      "properties/my_properties.html",
      {"properties": properties, "dealer_profile": dealer_profile},
  )


@login_required
def dealer_profile_view(request):
  profile, _ = DealerProfile.objects.get_or_create(
      user=request.user,
      defaults={"full_name": request.user.username, "phone_number": ""},
  )

  if request.method == "POST":
    profile.full_name = (
        request.POST.get("full_name", "").strip() or request.user.username
    )
    profile.agency_name = request.POST.get("agency_name", "").strip()
    profile.phone_number = request.POST.get("phone_number", "").strip()
    profile.whatsapp_number = request.POST.get("whatsapp_number", "").strip()
    profile.working_areas = request.POST.get("working_areas", "").strip()
    profile.save()
    messages.success(request, "Dealer profile save ho gayi hai.")
    return redirect("my_properties")

  return render(request, "properties/dealer_profile.html", {"profile": profile})


def signup_view(request):
  if request.method == "POST":
    form = UserCreationForm(request.POST)
    if form.is_valid():
      user = form.save()
      DealerProfile.objects.get_or_create(
          user=user,
          defaults={"full_name": user.username, "phone_number": ""},
      )
      login(request, user)
      return redirect("dealer_profile")
  else:
    form = UserCreationForm()
  return render(request, "registration/signup.html", {"form": form})