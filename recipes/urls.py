from django.urls import path
from . import views

urlpatterns = [
    
    path("", views.car_list, name="home"),
    
    path("about/", views.about_view, name="about"),

    path("cars/<int:pk>/", views.car_detail, name="car_detail"),
] 