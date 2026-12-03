from django.contrib import admin
from .models import Brand, Car, Comment

# Register your models here.

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ("title", "brand", "year", "horsepower", "price", "author", "created_at")

admin.site.register(Brand)
admin.site.register(Comment)