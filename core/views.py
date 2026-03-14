from django.contrib import messages

from django.shortcuts import render
from django.contrib.auth import login
from .forms import CreateUserForm
from django.contrib.auth.forms import AuthenticationForm

# Create your views here.
def signup(request):
    if request.method == 'POST':
        form = CreateUserForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = CreateUserForm()
    return render(request, 'core/signup.html', {'form': form})

def signin(request):
    current_user = request.user
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            
            user = form.get_user()
            login(request, user)
            
        else:
            messages.error(request, 'Invalid username or password.')
            
    else:
        form = AuthenticationForm()
    return render(request, 'core/signin.html', {'form': form, 'current_user': current_user})