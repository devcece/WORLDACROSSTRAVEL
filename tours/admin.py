from django.contrib import admin
from .models import TourPackage, Country, Destination, activity, Accommodation


admin.site.register(TourPackage)
admin.site.register(Country)
admin.site.register(Destination)
admin.site.register(activity)
admin.site.register(Accommodation)