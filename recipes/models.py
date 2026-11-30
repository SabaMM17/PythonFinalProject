from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Brand(models.Model):
  
  name = models.CharField(max_length=100)

  country = models.CharField(max_length=100)

  def __str__(self):
    return self.name



class Car(models.Model):
  
  brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
  title = models.CharField(max_length=150)
  year = models.IntegerField()
  horsepower = models.IntegerField()
  description = models.TextField()
  author = models.ForeignKey(User, on_delete=models.CASCADE)
  created_at = models.DateTimeField(auto_now_add=True)

  def __str__(self):
    return self.title



class Comment(models.Model):
  
  car = models.ForeignKey(Car, on_delete=models.CASCADE)
  author = models.ForeignKey(User, on_delete=models.CASCADE)
  rating = models.IntegerField()
  text = models.TextField()
  created_at = models.DateTimeField(auto_now_add=True)

  def __str__(self):
    return self.text