from django.db import models
from django.core.validators import MinValueValidator

class AuditableModel(models.Model):
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    class Meta:
        abstract = True

class Tag(AuditableModel):
    name = models.CharField(max_length=75, unique=True)

    class Meta:        
        ordering = ['name']

    def __str__(self):
        return self.name   

class Category(AuditableModel):
    name = models.CharField(max_length=100, unique=True)    

    class Meta:
        verbose_name_plural = 'categories'
        ordering = ['name']

    def __str__(self):
        return self.name

class Product(AuditableModel):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2, validators=[MinValueValidator(0)])
    sku = models.CharField(max_length=50, unique=True)

    # Each product can be categorized under one category
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='products')

    # Each product can have multiple tags
    tags = models.ManyToManyField(Tag, related_name='products', blank=True)

    def __str__(self):
        return self.name

