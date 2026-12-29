from itertools import product

from django.db.models import Q
from django.shortcuts import render, get_object_or_404
from django.views.generic.base import View

from home.models import Product, Category
from orders.forms import CartAddForm


# Create your views here.

class ProductListView(View):
    def get(self, request, category_slug=None):
        products = Product.objects.all().filter(available=True)
        categories = Category.objects.all().filter(is_sub=False)
        if category_slug:
            category = get_object_or_404(Category, slug=category_slug)
            # a parent category also shows the products of its sub categories
            products = products.filter(
                Q(category=category) | Q(category__sub_category=category)
            ).distinct()

        return render(request, 'home/index.html', {'products': products, 'categories': categories})

class ProductDetailView(View):
    form_class = CartAddForm
    def get(self, request, slug):
        form = self.form_class()
        product = get_object_or_404(Product, slug=slug)
        return render(request, 'home/detail.html', {'product': product, 'form': form})


class ProductSearchView(View):
    def get(self, request):
        query = request.GET.get('q', '')
        products=Product.objects.filter(
            available=True,
        ).filter(
            Q(name__icontains=query) |
            Q(description__icontains=query)
        ) if query else Product.objects.none()

        categories = Category.objects.filter(is_sub=False)

        return render(request,'home/index.html', {
            'products': products,
            'categories': categories,
            'query': query})
