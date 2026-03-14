# payments/models.py
from django.db import models
from booking.models import Booking

class Payment(models.Model):

    PAYMENT_METHODS = (
        ('MPESA', 'MPesa'),
        ('CARD', 'Card'),
        ('BANK', 'Bank Transfer'),
    )

    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name="payments")
    amount_paid = models.DecimalField(max_digits=14, decimal_places=2)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHODS)
    transaction_id = models.CharField(max_length=150)
    payment_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment for Booking #{self.booking.id}"


class Invoice(models.Model):
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE)
    invoice_number = models.CharField(max_length=100, unique=True)
    issued_date = models.DateTimeField(auto_now_add=True)
    is_paid = models.BooleanField(default=False)

    def __str__(self):
        return self.invoice_number


    def __str__(self):
        return f"{self.from_currency} to {self.to_currency}"
