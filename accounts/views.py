# accounts/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm

def home(request):
    if request.user.is_authenticated:
        return redirect('profile')
    return render(request, 'home.html')

@login_required
def profile(request):
    return render(request, 'accounts/profile.html')

def custom_login(request):
    if request.user.is_authenticated:
        return redirect('profile')
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            from django.contrib.auth import login
            login(request, form.get_user())
            return redirect('profile')
    else:
        form = AuthenticationForm(request)
    
    return render(request, 'accounts/login.html', {'form': form})