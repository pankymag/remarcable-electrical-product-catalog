from django.shortcuts import render
from django.db.models import Q
from django.core.paginator import Paginator

from .models import Product, Tag, Category

# Search and/or Filter products
def product_list(request):
    prod_desc = request.GET.get('prod_desc', '').strip()
    category_id = request.GET.get('category')
    tags = request.GET.getlist('tags')    

    query = Q()

    if prod_desc:
        query &= (Q(name__icontains=prod_desc) | Q(description__icontains=prod_desc))

    if category_id and category_id.isdigit():    
        query &= Q(category=int(category_id))

    tag_ids = []
    if (tags):       
        tag_ids = [
            int(val) for val in tags if val.isdigit()
        ]
        if tag_ids:
            query &= Q(tags__in=tag_ids) 

    products = (Product.objects.filter(query)
            .select_related('category')
            .prefetch_related('tags')
            .distinct()
            .order_by("name"))
    
    paginator = Paginator(products, 10)
    page_obj = paginator.get_page(request.GET.get('page'))

    params = request.GET.copy()
    params.pop('page', None)

    context = {
    'page_obj': page_obj,
    'querystring': params.urlencode(),
    'categories': Category.objects.all(),
    'tags': Tag.objects.all(),
    'selected_tags': tag_ids
    }
    return render(request, 'catalog/product_list.html', context)
    