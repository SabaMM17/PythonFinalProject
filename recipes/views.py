from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from .models import Brand, Car, Comment
from .forms import CarForm, CommentForm




def car_list(request):
  
  q = request.GET.get("q")
  brand_id = request.GET.get("brand")

  cars = Car.objects.all().order_by("-created_at")

  if q:
    cars = cars.filter(title__icontains=q)

  if brand_id:
    cars = cars.filter(brand_id=brand_id)

  context = {
    "cars": cars,
    "brands": Brand.objects.all(),
  }
  return render(request, "index.html", context)

def about_view(request):
  return render(request, "about.html")

def car_detail(request, pk):
  car = get_object_or_404(Car, pk=pk)
  comments = Comment.objects.filter(car=car).order_by("-created_at")
  form = CommentForm()

  if request.method == "POST":
    if not request.user.is_authenticated:
      return redirect("login")

    form = CommentForm(request.POST)
    if form.is_valid():
      Comment.objects.create(
        car=car,
        author=request.user,
        rating=form.cleaned_data["rating"],
        text=form.cleaned_data["text"],
      )
      return redirect("car_detail", pk=car.pk)

  context = {
    "car": car,
    "comments": comments,
    "form": form,
  }
  return render(request, "car_detail.html", context)

@login_required

def car_create(request):


  form = CarForm()

  if request.method == "POST":
    form = CarForm(request.POST)
    if form.is_valid():
      car = form.save(commit=False)
      car.author = request.user
      car.save()
      return redirect("home")

  return render(request, "car_form.html", {"form": form, "title": "Add Car"})

@login_required
def car_edit(request, pk):

  car = get_object_or_404(Car, pk=pk)
  if car.author != request.user:
    raise PermissionDenied

  form = CarForm(instance=car)
  if request.method == "POST":
    form = CarForm(request.POST, instance=car)
    if form.is_valid():
      form.save()
      return redirect("car_detail", pk=car.pk)

  return render(request, "car_form.html", {"form": form, "title": "Edit Car"})


@login_required

def car_delete(request, pk):

  car = get_object_or_404(Car, pk=pk)
  if car.author != request.user:
    raise PermissionDenied

  if request.method == "POST":
    car.delete()
    return redirect("home")

  return render(request, "car_delete.html", {"car": car})