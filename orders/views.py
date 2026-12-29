import datetime
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from .forms import CartAddForm, CouponAddForm
from home.models import Product
from .cart import Cart
from .models import Order, OrderItem, Coupon


# Create your views here.

class CartView(View):
    def get(self, request):
        cart = Cart(request)
        return render(request,'orders/cart.html',{'cart':cart})

class CartAddView(View):
    def post(self,request, product_id):
        cart = Cart(request)
        product = get_object_or_404(Product, id=product_id)
        form = CartAddForm(request.POST)
        if form.is_valid():
            cart.add(product, quantity=form.cleaned_data['quantity'])
        return redirect('orders:cart')


class CartRemoveView(View):
    def get(self, request, product_id):
        cart = Cart(request)
        product = get_object_or_404(Product, id=product_id)
        cart.remove(product)
        return redirect('orders:cart')


class OrderDetailsView(LoginRequiredMixin,View):
    form_class = CouponAddForm
    def get(self, request, order_id):
        order = get_object_or_404(Order, id=order_id, user=request.user)
        form = self.form_class()
        return render(request, 'orders/details.html', {'order': order, 'form': form})

class OrderCreateView(LoginRequiredMixin,View):
    def get(self, request):
        cart = Cart(request)
        order = Order.objects.create(user=request.user)
        for item in cart:
            OrderItem.objects.create(order=order, product=item['product'], price=item['price'], quantity=item['quantity'])
        cart.clear()
        return redirect('orders:order_details', order_id=order.id)

class CouponApplyView(LoginRequiredMixin,View):
    form_class = CouponAddForm
    def post(self, request, order_id):
        now = datetime.datetime.now()
        form = CouponAddForm(request.POST)
        if form.is_valid():
            code = form.cleaned_data['code']
            try:
                coupon = Coupon.objects.get(code=code, active=True, valid_to__gte=now, valid_from__lte=now)
            except Coupon.DoesNotExist:
                messages.error(request, 'Invalid Coupon Code')
                return redirect('orders:order_details', order_id=order_id)
            order = get_object_or_404(Order, id=order_id, user=request.user)
            order.discount = coupon.discount
            order.save()

        return redirect('orders:order_details', order_id=order_id)