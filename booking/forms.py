from django import forms
from .models import Booking

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = [ 'tours', 'travel_date', 'number_of_travelers', 'total_price', 'currency', 'status']
        widgets = {
            'tours': forms.Select(),
            'travel_date': forms.DateInput(attrs={'type': 'date'}),
            'number_of_travelers': forms.NumberInput(attrs={'min': 1}),
            'total_price': forms.NumberInput(attrs={'readonly': 'readonly'}),
            'currency': forms.TextInput(attrs={'readonly': 'readonly'}),
            'status': forms.Select(attrs={'disabled': 'disabled'}),
        }
        
        