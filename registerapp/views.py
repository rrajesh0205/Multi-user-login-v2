from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_not_required
from django.contrib.auth.models import User, auth
from django.contrib import messages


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
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        username = request.POST['username']
        password1 = request.POST['password1']
        password2 = request.POST['password2']
        email = request.POST['email']
        if password1 == password2:
            if User.objects.filter(username=username).exists():
                messages.info(request, 'The Username has been taken')
                return redirect('scene1')

            elif User.objects.filter(email=email).exists():
                messages.info(request, 'The email exists in the Database already')
                return redirect('scene2')
            else:
                user = User.objects.create_user(first_name=first_name, last_name=last_name, username=username,  password=password1, email=email)
                user.save()
                messages.info(request, 'User created. Please Login to Continue...')
                return redirect('scene4')
        else:
            print("The Passwords are not matching")
            return redirect('scene3')
        
    else:
        return render(request,'register.html')    


