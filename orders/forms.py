from django import forms
from .models import Order

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['customer_name', 'customer_email', 'quantity']  # <-- เพิ่มบรรทัดนี้ (ปรับชื่อฟิลด์ให้ตรงกับใน models.py ของคุณ)
def __init__(self, *args, **kwargs):
# รับ object ของ Event เข้ามาเพื่อใช้ตรวจสอบสต็อก
    self.event = kwargs.pop('event', None)
    super().__init__(*args, **kwargs)
def clean_quantity(self):
    quantity = self.cleaned_data.get('quantity')
    if quantity is not None and quantity <= 0:
        raise forms.ValidationError("จํา นวนตั๋วต้องมากกว่า 0 ใบ")
    if self.event and quantity > self.event.available_tickets:
        raise forms.ValidationError(
f"ขออภัย บัตรคงเหลือไม่เพียงพอ (เหลือเพียง{self.event.available_tickets} ใบ)"
)
    return quantity