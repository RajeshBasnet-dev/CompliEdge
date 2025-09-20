from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from users.models import User
from governance.models import Policy
from risk.models import Risk
from compliance.models import ComplianceChecklist, ComplianceAudit

@login_required
def home(request):
    """
    Main dashboard view with overview of all modules
    """
    # User statistics
    total_users = User.objects.count()
    users_by_role = User.objects.values('role').annotate(count=Count('role'))
    
    # Policy statistics
    total_policies = Policy.objects.count()
    policies_by_status = Policy.objects.values('status').annotate(count=Count('status'))
    
    # Risk statistics
    total_risks = Risk.objects.count()
    risks_by_priority = Risk.objects.values('priority').annotate(count=Count('priority'))
    risks_by_status = Risk.objects.values('status').annotate(count=Count('status'))
    
    # Compliance statistics
    total_checklists = ComplianceChecklist.objects.count()
    checklists_by_status = ComplianceChecklist.objects.values('status').annotate(count=Count('status'))
    total_audits = ComplianceAudit.objects.count()
    
    context = {
        'total_users': total_users,
        'users_by_role': users_by_role,
        'total_policies': total_policies,
        'policies_by_status': policies_by_status,
        'total_risks': total_risks,
        'risks_by_priority': risks_by_priority,
        'risks_by_status': risks_by_status,
        'total_checklists': total_checklists,
        'checklists_by_status': checklists_by_status,
        'total_audits': total_audits,
    }
    
    return render(request, 'dashboard/home.html', context)

@login_required
def analytics(request):
    """
    Detailed analytics dashboard
    """
    # This would include more detailed charts and graphs
    # For now, we'll just pass the same data
    return render(request, 'dashboard/analytics.html')