from django.http import HttpResponse
def create_order(request):
    return HttpResponse("<h1>Orders App</h1><p>สร้างคําสั่งซื้อสําเร็จ! กําลังรอชําระเงิน...</p>")
# Create your views here.
from django.shortcuts import render, get_object_or_404, redirect
from events.models import Event
from .models import Order
from .forms import OrderForm
def create_order(request, event_id):
    event = get_object_or_404(Event, pk=event_id)
    if request.method == 'POST':
        form = OrderForm(request.POST, event=event)
        if form.is_valid():
           order = form.save(commit=False)
           order.event = event
           order.save()
           event.available_tickets -= order.quantity
           event.save()
# 3. ใช้ PRG Pattern (Post/Redirect/Get) ป้องกันการกด Refreshแล้วสั่งซื้อซ้ํา
        return redirect('order-success', order_id=order.id)
    else:
        form = OrderForm(event=event)
    return render(request, 'orders/order_form.html', {
'form': form,
'event': event,
})
def order_success(request, order_id):
    order = get_object_or_404(Order.objects.select_related('event'),
pk=order_id)
    total_price = order.event.price * order.quantity
    return render(request, 'orders/order_success.html', {
        'order': order,
        'total_price': total_price,
})