
from django.shortcuts import render, redirect
from .models import Brand, Car, Comment
from .forms import CommentForm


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


def about_view(request):
  return render(request, "about.html")


def car_detail(request, pk):

  car = Car.objects.get(id=pk)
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
      return redirect("car_detail", pk=car.id)

  context = {
    "car": car,
    "comments": comments,
    "form": form,
  }
  return render(request, "car_detail.html", context)