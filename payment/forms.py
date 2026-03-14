from django import forms
from .models import Payment

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['booking', 'amount', 'currency', 'payment_method', 'status']
        widgets = {
            'booking': forms.Select(),
            'amount': forms.NumberInput(attrs={'readonly': 'readonly'}),
            'currency': forms.TextInput(attrs={'readonly': 'readonly'}),
            'payment_method': forms.Select(),
            'status': forms.Select(attrs={'disabled': 'disabled'}),
        }