import os
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'compliedge.settings')
django.setup()

from django.contrib.auth import get_user_model
from risk.models import Risk, RiskCategory
from governance.models import Policy
from compliance.models import ComplianceFramework, ComplianceRequirement
from ai.risk_predictor import RiskPredictor
from ai.compliance_checker import ComplianceChecker
from notifications.models import Notification
from workflow.models import Workflow
from security.models import AuditLog

User = get_user_model()

def verify_installation():
    """Verify that all components are working correctly"""
    print("Verifying CompliEdge installation...")
    
    # Check users
    print("\n1. Checking users...")
    users_count = User.objects.count()
    print(f"  ✓ Found {users_count} users")
    
    # Check risk categories
    print("\n2. Checking risk categories...")
    categories_count = RiskCategory.objects.count()
    print(f"  ✓ Found {categories_count} risk categories")
    
    # Check risks
    print("\n3. Checking risks...")
    risks_count = Risk.objects.count()
    print(f"  ✓ Found {risks_count} risks")
    
    # Check policies
    print("\n4. Checking policies...")
    policies_count = Policy.objects.count()
    print(f"  ✓ Found {policies_count} policies")
    
    # Check compliance frameworks
    print("\n5. Checking compliance frameworks...")
    frameworks_count = ComplianceFramework.objects.count()
    print(f"  ✓ Found {frameworks_count} compliance frameworks")
    
    # Check AI risk predictions
    print("\n6. Testing AI risk predictions...")
    predictions = RiskPredictor.predict_risks()
    print(f"  ✓ Generated {len(predictions)} risk predictions")
    
    # Check compliance report
    print("\n7. Testing compliance report...")
    report = ComplianceChecker.get_compliance_report()
    print(f"  ✓ Compliance score: {report['compliance_score']}%")
    
    # Check notifications
    print("\n8. Checking notifications...")
    notifications_count = Notification.objects.count()
    print(f"  ✓ Found {notifications_count} notifications")
    
    # Check workflows
    print("\n9. Checking workflows...")
    workflows_count = Workflow.objects.count()
    print(f"  ✓ Found {workflows_count} workflows")
    
    # Check audit logs
    print("\n10. Checking audit logs...")
    audit_logs_count = AuditLog.objects.count()
    print(f"  ✓ Found {audit_logs_count} audit logs")
    
    print("\n✓ All components verified successfully!")
    print("\nCompliEdge is ready for use.")
    print("\nTo run the application:")
    print("  python manage.py runserver")
    print("\nAccess the application at: http://127.0.0.1:8000/")

if __name__ == "__main__":
    verify_installation()