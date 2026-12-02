from django.shortcuts import render
from .models import Brand, Car

# Create your views here.

def car_list(request):
  q = request.GET.get("q")
  brand_id = request.GET.get("brand")

  cars = Car.objects.all()

  if q:
    cars = cars.filter(title__icontains=q)

  if brand_id:
    cars = cars.filter(brand_id=brand_id)

  context = {
    "cars": cars,
    "brands": Brand.objects.all(),
  }
  return render(request, "index.html", context)

def home_view(request):
  return render(request, "index.html")

def about_view(request):
  return render(request, "about.html")

def login_view(request):
  return render(request, "login.html")

def register_view(request):
  return render(request, "register.html")