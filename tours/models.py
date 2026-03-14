from django.db import models


class Destination(models.Model):
    name = models.CharField(max_length=200)
    country = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='destinations/')

    def __str__(self):
        return f"{self.name}, {self.country}"
    
class Country(models.Model):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='countries')
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10)

    def __str__(self):
        return self.name
    
class Accommodation(models.Model):
    # destination = models.ForeignKey(Destination, on_delete=models.CASCADE)
    country = models.ForeignKey(Country, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField()
    thumbnail = models.ImageField(upload_to='accommodations/')
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name

class activity(models.Model):
    # destination = models.ForeignKey(Destination, on_delete=models.CASCADE)
    country = models.ForeignKey(Country, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField()
    accomodation = models.ForeignKey(Accommodation, on_delete=models.CASCADE, related_name='activities')
    thumbnail = models.ImageField(upload_to='activities/')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration = models.DurationField()

    def __str__(self):
        return self.name
    
class TourPackage(models.Model):
    title = models.CharField(max_length=255)
    activity = models.ManyToManyField(activity, related_name='tour_packages')
    duration_days = models.PositiveIntegerField()
    base_price = models.DecimalField(max_digits=12, decimal_places=2)
    currency = models.CharField(max_length=10, default='KES')
    available_slots = models.PositiveIntegerField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title