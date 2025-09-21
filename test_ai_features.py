import os
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'compliedge.settings')
django.setup()

from ai.risk_predictor import RiskPredictor
from ai.compliance_checker import ComplianceChecker
from notifications.services import NotificationService
from django.contrib.auth import get_user_model

User = get_user_model()

def test_ai_features():
    print("Testing AI features...")
    
    # Test risk predictions
    print("Testing risk predictions...")
    predictions = RiskPredictor.predict_risks()
    print(f"Generated {len(predictions)} risk predictions")
    for prediction in predictions:
        print(f"- {prediction['title']}: {prediction['priority']} priority")
    
    # Test policy compliance risks
    print("\nTesting policy compliance risks...")
    policy_risks = RiskPredictor.predict_policy_compliance_risks()
    print(f"Identified {len(policy_risks)} policy compliance risks")
    for risk in policy_risks:
        print(f"- {risk['policy_title']}: {risk['priority']} priority")
    
    # Test compliance report
    print("\nTesting compliance report...")
    report = ComplianceChecker.get_compliance_report()
    print(f"Compliance score: {report['compliance_score']}%")
    print(f"Total overdue items: {report['total_overdue_items']}")
    
    # Test sending notifications
    print("\nTesting notification sending...")
    
    # Get users to send notifications to
    admin_users = User.objects.filter(role=User.Role.ADMIN)
    manager_users = User.objects.filter(role=User.Role.MANAGER)
    
    if admin_users.exists():
        admin = admin_users.first()
        # Send a test notification
        NotificationService.send_in_app_notification(
            admin,
            "Test Notification",
            "This is a test notification from the AI system.",
            notification_type='INFO',
            priority='MEDIUM'
        )
        print(f"Sent test notification to {admin.username}")
    
    print("AI features test completed!")

if __name__ == "__main__":
    test_ai_features()