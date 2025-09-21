# Company-Based Access Filtering Examples

This document provides examples of how to implement company-based access filtering in your Django views.

## 1. Function-Based Views with Decorators

### Basic Company Access
```python
from permissions.company_decorators import company_required

@company_required
def dashboard_view(request):
    # Only users associated with a company can access this view
    return render(request, 'dashboard/home.html')
```

### Role and Company Access
```python
from permissions.company_decorators import company_access_required
from users.models import User

@company_access_required(allowed_roles=[User.Role.ADMIN, User.Role.MANAGER])
def manage_policies_view(request):
    # Only Admin and Manager users associated with a company can access this view
    policies = Policy.objects.filter(company=request.user.company)
    return render(request, 'governance/policy_list.html', {'policies': policies})
```

## 2. Class-Based Views with Mixins

### Basic Company Access
```python
from permissions.company_mixins import CompanyRequiredMixin

class DashboardView(CompanyRequiredMixin, TemplateView):
    template_name = 'dashboard/home.html'
```

### Role and Company Access
```python
from permissions.company_mixins import CompanyRoleRequiredMixin
from users.models import User

class PolicyListView(CompanyRoleRequiredMixin, ListView):
    model = Policy
    template_name = 'governance/policy_list.html'
    context_object_name = 'policies'
    allowed_roles = [User.Role.ADMIN, User.Role.MANAGER]
    
    def get_queryset(self):
        # Filter policies by the user's company
        return Policy.objects.filter(company=self.request.user.company)
```

### Object-Level Company Access
```python
from permissions.company_mixins import SameCompanyRequiredMixin

class PolicyDetailView(SameCompanyRequiredMixin, DetailView):
    model = Policy
    template_name = 'governance/policy_detail.html'
    context_object_name = 'policy'
    model_field = 'company'  # The field in Policy model that references Company
    
    def get_queryset(self):
        # Ensure the policy belongs to the user's company
        return Policy.objects.filter(company=self.request.user.company)
```

## 3. Data Filtering in Views

### Filtering QuerySets by Company
```python
from django.shortcuts import render
from governance.models import Policy
from risk.models import Risk
from compliance.models import ComplianceChecklist

def company_dashboard(request):
    # Filter all data by the user's company
    policies = Policy.objects.filter(company=request.user.company)
    risks = Risk.objects.filter(company=request.user.company)
    compliance_items = ComplianceChecklist.objects.filter(company=request.user.company)
    
    context = {
        'policies': policies,
        'risks': risks,
        'compliance_items': compliance_items,
    }
    return render(request, 'dashboard/company_dashboard.html', context)
```

### Admin View for All Companies
```python
from django.contrib.admin.views.decorators import staff_member_required

@staff_member_required
def admin_company_overview(request):
    # Admin can see all companies
    companies = Company.objects.all().prefetch_related('employees')
    
    context = {
        'companies': companies,
    }
    return render(request, 'admin/company_overview.html', context)
```

## 4. Form Handling with Company Association

### Creating Objects with Company Association
```python
from django.shortcuts import render, redirect
from governance.forms import PolicyForm

def create_policy(request):
    if request.method == 'POST':
        form = PolicyForm(request.POST)
        if form.is_valid():
            policy = form.save(commit=False)
            # Automatically associate with user's company
            policy.company = request.user.company
            policy.created_by = request.user
            policy.save()
            return redirect('governance:policy_list')
    else:
        form = PolicyForm()
    
    return render(request, 'governance/policy_form.html', {'form': form})
```

## 5. Template Usage

### Displaying Company Information
```html
<!-- In templates, you can access company information like this -->
{% if user.company %}
    <div class="company-info">
        <h3>{{ user.company.company_name }}</h3>
        <p>Code: {{ user.company.company_code }}</p>
        <p>Employees: {{ user.company.employees.count }}</p>
    </div>
{% else %}
    <div class="alert alert-warning">
        <p>You are not associated with any company.</p>
        <a href="{% url 'users:profile' %}">Update your profile</a>
    </div>
{% endif %}
```

## 6. Model Updates for Company Association

### Adding Company Field to Existing Models
```python
# In your models (governance, risk, compliance apps)
class Policy(models.Model):
    # ... existing fields ...
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='policies')
    
    class Meta:
        # Ensure unique constraints within company
        unique_together = ('company', 'title')

class Risk(models.Model):
    # ... existing fields ...
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='risks')

class ComplianceChecklist(models.Model):
    # ... existing fields ...
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='compliance_checklists')
```

## 7. Admin Configuration

### Registering Company Model in Admin
```python
# In users/admin.py
from django.contrib import admin
from .models import Company

@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'company_code', 'created_by', 'created_at', 'employee_count']
    list_filter = ['created_at']
    search_fields = ['company_name', 'company_code']
    
    def employee_count(self, obj):
        return obj.employees.count()
    employee_count.short_description = 'Number of Employees'
```

These examples show how to implement company-based access control throughout your Django application. The key principles are:

1. Use decorators or mixins to enforce access control
2. Filter data by company in views
3. Automatically associate new objects with the user's company
4. Provide clear error messages when access is denied
5. Allow admins to view all companies while restricting regular users