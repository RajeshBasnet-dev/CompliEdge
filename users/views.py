from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib import messages
from django.urls import reverse_lazy
from django.core.exceptions import ObjectDoesNotExist
from .forms import CustomUserCreationForm, UserProfileForm
from .models import User, UserProfile, Company
from permissions.decorators import admin_required, manager_required, auditor_required, employee_required
from permissions.utils import can_manage_users

class CustomLoginView(LoginView):
    template_name = 'users/login.html'
    redirect_authenticated_user = True
    success_url = reverse_lazy('dashboard:home')
    
    def get_success_url(self):
        return reverse_lazy('dashboard:home')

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
    except ObjectDoesNotExist:
        profile = UserProfile.objects.create(user=request.user)
    
    profile_form = UserProfileForm(instance=profile)
    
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
            
            # Handle company code update (only for admin/manager)
            if request.user.role in [User.Role.ADMIN, User.Role.MANAGER]:
                company_code = request.POST.get('company_code')
                if company_code:
                    try:
                        company = Company.objects.get(company_code=company_code)
                        user.company = company
                    except Company.DoesNotExist:
                        messages.error(request, 'Invalid company code.')
                        return redirect('users:profile')
            
            user.save()
            messages.success(request, 'Your personal information has been updated!')
            return redirect('users:profile')
    
    return render(request, 'users/profile.html', {
        'profile_form': profile_form,
        'can_manage_users': can_manage_users(request.user)
    })

@admin_required
def user_list(request):
    """
    Display list of all users (Admin only)
    """
    users = User.objects.all()
    return render(request, 'users/user_list.html', {'users': users})

@admin_required
def user_detail(request, pk):
    """
    Display user details (Admin only)
    """
    user = get_object_or_404(User, pk=pk)
    return render(request, 'users/user_detail.html', {'user': user})

@admin_required
def user_create(request):
    """
    Create a new user (Admin only)
    """
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, f'User {user.username} created successfully!')
            return redirect('users:user_list')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'users/user_form.html', {'form': form, 'title': 'Create User'})

@admin_required
def user_edit(request, pk):
    """
    Edit an existing user (Admin only)
    """
    user = get_object_or_404(User, pk=pk)
    
    if request.method == 'POST':
        # For simplicity, we're not implementing a full user edit form here
        # In a real application, you would create a proper form for editing users
        user.first_name = request.POST.get('first_name', user.first_name)
        user.last_name = request.POST.get('last_name', user.last_name)
        user.email = request.POST.get('email', user.email)
        user.role = request.POST.get('role', user.role)
        
        # Handle company code update
        company_code = request.POST.get('company_code')
        if company_code:
            try:
                company = Company.objects.get(company_code=company_code)
                user.company = company
            except Company.DoesNotExist:
                messages.error(request, 'Invalid company code.')
                return redirect('users:user_edit', pk=pk)
        
        user.save()
        messages.success(request, f'User {user.username} updated successfully!')
        return redirect('users:user_list')
    
    return render(request, 'users/user_form.html', {
        'user': user,
        'title': 'Edit User',
        'roles': User.Role.choices
    })

@admin_required
def create_company(request):
    """
    Create a new company (Admin only)
    """
    if request.method == 'POST':
        company_name = request.POST.get('company_name')
        company_code = request.POST.get('company_code')
        
        if company_name and company_code:
            try:
                company = Company.objects.create(
                    company_name=company_name,
                    company_code=company_code,
                    created_by=request.user
                )
                messages.success(request, f'Company {company_name} created successfully with code: {company_code}')
            except Exception as e:
                messages.error(request, f'Error creating company: {str(e)}')
        else:
            messages.error(request, 'Please provide both company name and code.')
        
        return redirect('users:create_company')
    
    # Generate a list of existing companies
    companies = Company.objects.all()
    return render(request, 'users/create_company.html', {'companies': companies})

@login_required
def delete_account(request):
    """
    Delete the user's account with confirmation
    """
    if request.method == 'POST':
        # Check if the user confirmed the deletion
        if request.POST.get('confirm') == 'yes':
            user = request.user
            username = user.username
            user.delete()
            messages.success(request, f'Account {username} has been successfully deleted.')
            return redirect('users:login')
        else:
            messages.info(request, 'Account deletion cancelled.')
            return redirect('users:profile')
    
    return render(request, 'users/delete_account.html')
