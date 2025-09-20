from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib import messages
from django.urls import reverse_lazy
from .forms import CustomUserCreationForm, UserProfileForm
from .models import User, UserProfile

class CustomLoginView(LoginView):
    template_name = 'users/login.html'
    redirect_authenticated_user = True

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}!')
            login(request, user)
            return redirect('dashboard:home')
    else:
        form = CustomUserCreationForm()
    return render(request, 'users/register.html', {'form': form})

@login_required
def profile(request):
    try:
        profile = request.user.userprofile
    except UserProfile.DoesNotExist:
        profile = UserProfile.objects.create(user=request.user)
    
    # Handle form submissions
    if request.method == 'POST':
        # Determine which form is being submitted
        if 'profile_submit' in request.POST:
            # Profile form submission
            profile_form = UserProfileForm(request.POST, request.FILES, instance=profile)
            if profile_form.is_valid():
                profile_form.save()
                messages.success(request, 'Your profile has been updated!')
                return redirect('users:profile')
        elif 'user_submit' in request.POST:
            # User info form submission
            user = request.user
            user.first_name = request.POST.get('first_name', user.first_name)
            user.last_name = request.POST.get('last_name', user.last_name)
            user.email = request.POST.get('email', user.email)
            user.phone = request.POST.get('phone', user.phone)
            user.save()
            messages.success(request, 'Your personal information has been updated!')
            return redirect('users:profile')
    else:
        profile_form = UserProfileForm(instance=profile)
    
    return render(request, 'users/profile.html', {
        'profile_form': profile_form,
    })