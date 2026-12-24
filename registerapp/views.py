from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_not_required
from django.contrib.auth.models import User, auth
from django.contrib import messages
from django.contrib import messages
from django.contrib.auth.decorators import login_not_required
from django.shortcuts import redirect, render
from .forms import CustomUserCreationForm

# Create your views here.
@login_not_required
def scene1(request):
    return render(request, 'scene1.html')

@login_not_required
def scene2(request):
    return render(request, 'scene2.html')

@login_not_required
def scene3(request):
    return render(request, 'scene3.html')

@login_not_required
def scene4(request): 
    return render(request, 'scene4.html')

def logout(request):
    auth.logout(request)
    return redirect('login')

@login_not_required
def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'User created. Please log in to continue.')
            return redirect('login')  # Replace 'login' with your login URL name
    else:
        form = CustomUserCreationForm()

    return render(request, 'register.html', {'form': form})

