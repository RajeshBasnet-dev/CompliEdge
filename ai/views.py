from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .risk_predictor import RiskPredictor
from .compliance_checker import ComplianceChecker

@login_required
def risk_predictions(request):
    """
    Display AI-driven risk predictions
    """
    # Get predictions
    predictions = RiskPredictor.predict_risks()
    compliance_risks = RiskPredictor.predict_policy_compliance_risks()
    
    return render(request, 'ai/risk_predictions.html', {
        'predictions': predictions,
        'compliance_risks': compliance_risks
    })

@login_required
def api_risk_predictions(request):
    """
    API endpoint for risk predictions (JSON response)
    """
    predictions = RiskPredictor.predict_risks()
    compliance_risks = RiskPredictor.predict_policy_compliance_risks()
    
    return JsonResponse({
        'risk_predictions': predictions,
        'compliance_risks': compliance_risks
    })

@login_required
def compliance_report(request):
    """
    Display automated compliance report
    """
    report = ComplianceChecker.get_compliance_report()
    
    return render(request, 'ai/compliance_report.html', {
        'report': report
    })

@login_required
def api_compliance_report(request):
    """
    API endpoint for compliance report (JSON response)
    """
    report = ComplianceChecker.get_compliance_report()
    
    # Convert datetime objects to strings for JSON serialization
    def serialize_policy_issue(issue):
        return {
            'policy_title': issue['policy'].title,
            'policy_id': issue['policy'].id,
            'days_overdue': issue['days_overdue'],
            'severity': issue['severity']
        }
    
    def serialize_checklist_issue(issue):
        return {
            'checklist_title': issue['checklist'].task,
            'checklist_id': issue['checklist'].id,
            'days_overdue': issue['days_overdue'],
            'severity': issue['severity']
        }
    
    def serialize_audit_issue(issue):
        return {
            'audit_title': issue['audit'].name,
            'audit_id': issue['audit'].id,
            'days_overdue': issue['days_overdue'],
            'severity': issue['severity']
        }
    
    serialized_report = {
        'compliance_score': report['compliance_score'],
        'overdue_policies': [serialize_policy_issue(issue) for issue in report['overdue_policies']],
        'overdue_checklists': [serialize_checklist_issue(issue) for issue in report['overdue_checklists']],
        'overdue_audits': [serialize_audit_issue(issue) for issue in report['overdue_audits']],
        'total_overdue_items': report['total_overdue_items']
    }
    
    return JsonResponse(serialized_report)