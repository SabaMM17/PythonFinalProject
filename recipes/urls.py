from django.urls import path
from . import views


urlpatterns = [
    
    path("", views.car_list, name="home"),
    
    path("about/", views.about_view, name="about"),

    path("cars/<int:pk>/", views.car_detail, name="car_detail"),


    path("cars/add/", views.car_create, name="car_create"),

    path("cars/<int:pk>/edit/", views.car_edit, name="car_edit"),

    path("cars/<int:pk>/delete/", views.car_delete, name="car_delete"),
] 