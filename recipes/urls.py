from django.urls import path
from . import views

urlpatterns = [
    
    path("", views.car_list, name="home"),
    
    path("about/", views.about_view, name="about"),
    path("login/", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),
] 