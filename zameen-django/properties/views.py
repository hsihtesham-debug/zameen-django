from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Property
from .forms import PropertyForm


def property_list(request):
  properties = Property.objects.select_related("owner").order_by("-created_at")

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
  prop = get_object_or_404(Property, pk=pk)
  return render(request, "properties/detail.html", {"prop": prop})


@login_required
def add_property(request):
  if request.method == "POST":
    form = PropertyForm(request.POST, request.FILES)
    if form.is_valid():
      prop = form.save(commit=False)
      prop.owner = request.user
      prop.save()
      return redirect("property_list")
  else:
    form = PropertyForm()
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
    return redirect("property_list")
  return render(request, "properties/delete_confirm.html", {"prop": prop})


def signup_view(request):
  if request.method == "POST":
    form = UserCreationForm(request.POST)
    if form.is_valid():
      user = form.save()
      login(request, user)
      return redirect("property_list")
  else:
    form = UserCreationForm()
  return render(request, "registration/signup.html", {"form": form})