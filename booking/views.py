from operator import ge

from django.shortcuts import render
from .models import Booking
# Create your views here.
from .forms import BookingForm
from tours.models import TourPackage

def booking_view(request):
    userbookings = Booking.objects.filter(client=request.user)
    tours = TourPackage.objects.all()
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.client = request.user
            booking.tours= form.cleaned_data['tour_package']
            booking.save()
            return render(request, 'booking/booking_success.html', {'userbookings': userbookings})
    else:
        form = BookingForm()
            
    return render(request, 'booking/booking_form.html', {'form': form, 'userbookings': userbookings, 'tours': tours})

    