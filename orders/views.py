from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Order, OrderedItem
from products.models import Product


@login_required
def show_cart(request):
    customer = request.user.customer_profile
    cart_obj, created = Order.objects.get_or_create(
        owner=customer,
        order_status=Order.CART_STAGE
    )
    return render(request, 'cart.html', {'cart': cart_obj})


@login_required
def remove_item_from_cart(request, pk):
    customer = request.user.customer_profile
    OrderedItem.objects.filter(pk=pk, owner__owner=customer).delete()
    return redirect('cart')


@login_required
def checkout_cart(request):
    if request.method == 'POST':
        customer = request.user.customer_profile
        order_obj = Order.objects.filter(
            owner=customer,
            order_status=Order.CART_STAGE
        ).first()

        if order_obj and order_obj.added_items.exists():
            total = sum(item.quantity * item.product.price
                        for item in order_obj.added_items.all())
            order_obj.order_status = Order.ORDER_CONFIRMED
            order_obj.total_price = total
            order_obj.save()
            messages.success(request, "Your order is processed. Your items will be delivered within 7 days")
        else:
            messages.error(request, "Unable to proceed. No item in cart")
    return redirect('cart')


@login_required
def add_to_cart(request):
    if request.method == 'POST':
        customer = request.user.customer_profile
        product_id = request.POST.get('product_id')
        quantity = int(request.POST.get('quantity', 1))

        cart_obj, created = Order.objects.get_or_create(
            owner=customer,
            order_status=Order.CART_STAGE
        )
        product = Product.objects.get(pk=product_id)

        ordered_item, created = OrderedItem.objects.get_or_create(
            product=product,
            owner=cart_obj,
            defaults={'quantity': quantity}
        )
        if not created:
            ordered_item.quantity += quantity
            ordered_item.save()

    return redirect('cart')