from urllib import request

from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def home_view(request): 
    user=request.user
    return render(request, "home.html", {"user": user})

def contact_view(*args, **kwargs): # *args, **kwargs
    return render(request, "contact.html")

def about_view(*args, **kwargs): # *args, **kwargs
    my_context = {
        "title": "Experience the difference with World Across Travel",
        "content": "Welcome to World Across Travel, your premier destination for unforgettable travel experiences.",
        "list": [
            "Personalized travel packages",
            "Expert travel planning",
            "Trusted partners worldwide",
            "Unforgettable experiences",
            "Your adventure starts here!",
            "Contact us today to start planning your dream vacation!",
        ]
        
    }
    return render(request, "about.html", my_context)


