from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import Group
from django.contrib import messages

# Create your views here.


def RegisterView(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Assign the user to a group
            Writer_group = Group.objects.get(name='Writer')
            user.groups.add(Writer_group)
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})


def LoginView(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        # Check if credentials are correct
        user = authenticate(request, username=username, password=password)

        if user is not None:
            # Log the user in (create session)
            login(request, user)
            return redirect('home')  # Redirect to home page after login
        else:
            # Invalid credentials
            messages.error(request, 'Invalid username or password')
    
    # If GET request or invalid login, show login form
    return render(request, 'login.html')

def LogoutView(request):
    logout(request)
    return redirect('login')