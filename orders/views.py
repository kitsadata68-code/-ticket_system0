from django.shortcuts import render, get_object_or_404, redirect
from django.db import transaction
from events.models import Event
from .forms import OrderForm
from .models import Order


def create_order(request, event_id):
    event = get_object_or_404(Event, id=event_id)

    if request.method == 'POST':
        form = OrderForm(request.POST, event=event)
        if form.is_valid():
            with transaction.atomic():
                event = Event.objects.select_for_update().get(id=event_id)
                order = form.save(commit=False)
                order.event = event
                order.total_price = event.price * order.quantity
                order.save()

                event.available_tickets -= order.quantity
                event.save()

            return redirect('orders:order_success', order_id=order.id)
    else:
        form = OrderForm(event=event)

    return render(request, 'orders/order_form.html', {
        'form': form,
        'event': event,
    })


def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'orders/order_success.html', {'order': order})