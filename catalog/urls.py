from django.urls import include, path
from . import views

app_name = 'catalog'

urlpatterns = [    
    path('', views.product_list, name='product_list'),
]