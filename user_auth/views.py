from django.shortcuts import render, redirect
from .models import CustomUser
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Create your views here.

def signup(request):

    if request.method == "POST":
        firstName = request.POST.get('firstName', "")
        lastName = request.POST.get('lastName', "")
        email = request.POST.get('email', "")
        password = request.POST.get('password', "")
        confirmPassword = request.POST.get("confirmPassword", "")
        accepted_terms = request.POST.get('accepted_terms') == 'on'

        context = {
            'firstName': firstName,
            'lastName': lastName,
            'email': email
        }

        if firstName and lastName and email and password and confirmPassword:
            if password == confirmPassword:
                if CustomUser.objects.filter(email=email).exists():
                    messages.error(request, 'Email already exists. Please choose a different email.')
                    return render(request, 'user_auth/register.html', context=context)
                
                if len(password) < 8:
                    messages.error(request, 'Password must be at least 8 characters long.')
                    return redirect('register')

                user = CustomUser.objects.create_user(email=email, first_name=firstName, last_name=lastName, accepted_terms=accepted_terms)
                user.set_password(password)
                user.save()
                messages.success(request, 'Registration successful. You can now log in.')
                return redirect('login')
            else:
                messages.error(request, 'Password and Confirm password do not match')
                return render(request, 'user_auth/register.html', context=context)
            
        
        if not firstName:
            messages.error(request, 'First name is required')
            return render(request, 'user_auth/register.html', context=context)
        
        if not lastName:
            messages.error(request, 'Last name is required')
            return render(request, 'user_auth/register.html', context=context)

        if not email:
            messages.error(request, 'Email is required')
            return render(request, 'user_auth/register.html', context=context)
        
        if not password:
            messages.error(request, 'Password is required')
            return render(request, 'user_auth/register.html', context=context)
    
    else:
        return render(request, 'user_auth/register.html')

def user_login(request):
    if request.method == "POST":
        email = request.POST.get('email', "")
        password = request.POST.get('password', "")

        user = authenticate(request, email=email, password=password)

        if user is not None:
            login(request, user)
            return redirect('profile')
        else:
            messages.error(request, 'Invalid email or password')
            return redirect('login')

    else:
        return render(request, 'user_auth/login.html')


@login_required(login_url='login')
def profile(request):

    if request.method == "POST":
        user = request.user
        user.first_name = request.POST.get('firstName', "")
        user.last_name = request.POST.get('lastName', "")
        user.address = request.POST.get('address', "")
        
        user.photo = request.FILES.get('photo', "")
    
        print(user.photo)
        user.save()

        return redirect('profile')

    return render(request, 'profile.html')