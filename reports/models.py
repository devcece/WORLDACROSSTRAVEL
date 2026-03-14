from django.db import models

class Report(models.Model):
    title = models.CharField(max_length=255)
    booking = models.ForeignKey('booking.Booking', on_delete=models.CASCADE)
    payment = models.ForeignKey('payment.Payment', on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title