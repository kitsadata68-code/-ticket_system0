from django import forms
from .models import Order


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['customer_name', 'customer_email', 'quantity']

    def __init__(self, *args, **kwargs):
        self.event = kwargs.pop('event', None)
        super().__init__(*args, **kwargs)

    def clean_quantity(self):
        quantity = self.cleaned_data.get('quantity')
        if quantity is not None and quantity <= 0:
            raise forms.ValidationError("จำนวนตั๋วต้องมากกว่า 0 ใบ")
        if self.event and quantity is not None:
            if quantity > self.event.available_tickets:
                raise forms.ValidationError(
                    f"ขออภัย ตั๋วคงเหลือไม่เพียงพอ (เหลือเพียง {self.event.available_tickets} ใบ)"
                )
        return quantity