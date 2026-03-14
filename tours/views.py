from django.shortcuts import render

from .models import TourPackage
# Create your views here.
def tour_list(request):
    tours = TourPackage.objects.all()
    if request.method == 'POST':
        tour_id = request.POST.get('tour_id')
        tour = TourPackage.objects.get(id=tour_id)
        return render(request, 'tours/tour_detail.html', {'tour': tour})
    return render(request, 'tours/tour_list.html', {'tours': tours})


