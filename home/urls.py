from django.urls import path
from .views import ProductListView,ProductDetailView, ProductSearchView

app_name = 'home'

urlpatterns = [
    path('', ProductListView.as_view(), name='home'),
    path('category/<slug:category_slug>/', ProductListView.as_view(), name='category_filter'),
    path('search/', ProductSearchView.as_view(), name='search'),
    path('<slug:slug>/', ProductDetailView.as_view(), name='product_detail'),
]