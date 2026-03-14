# bookings/models.py
from django.db import models
from django.conf import settings
from tours.models import TourPackage

class Booking(models.Model):

    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('CONFIRMED', 'Confirmed'),
        ('CANCELLED', 'Cancelled'),
        ('COMPLETED', 'Completed'),
    )

    client = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    tour = models.ForeignKey(TourPackage, on_delete=models.CASCADE)
    travel_date = models.DateField()
    number_of_travelers = models.PositiveIntegerField()
    total_price = models.DecimalField(max_digits=14, decimal_places=2)
    currency = models.CharField(max_length=10)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        self.total_price = self.tour.base_price * self.number_of_travelers
        self.currency = self.tour.currency
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Booking #{self.id} - {self.client.username}"
