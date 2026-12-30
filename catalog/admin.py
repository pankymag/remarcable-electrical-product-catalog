from django.contrib import admin
from .models import Tag
from .models import Category
from .models import Product

# Register the models
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    ...

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    ...

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    ...

