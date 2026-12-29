from django.urls import path
from orders.views import CartAddView, CartView, CartRemoveView, OrderDetailsView, OrderCreateView, CouponApplyView

app_name = 'orders'

urlpatterns = [
    path('card/add/<int:product_id>/',CartAddView.as_view(),name='add'),
    path('cart/',CartView.as_view(),name='cart'),
    path('cart/remove/<int:product_id>/',CartRemoveView.as_view(),name='remove'),
    path('order/<int:order_id>/',OrderDetailsView.as_view(),name='order_details'),
    path('create/',OrderCreateView.as_view(),name='order_create'),
    path('apply/<int:order_id>/',CouponApplyView.as_view(),name='coupon_apply'),
]