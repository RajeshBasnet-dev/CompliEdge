import random
from datetime import datetime, timedelta
from django.utils import timezone
from risk.models import Risk, RiskCategory
from governance.models import Policy

class RiskPredictor:
    """
    Simple AI-driven risk predictor based on historical data and rule-based logic
    """
    
    @staticmethod
    def predict_risks(user_department=None, category=None):
        """
        Predict potential risks based on historical data
        """
        # Get historical risks
        historical_risks = Risk.objects.all()
        
        if not historical_risks.exists():
            return []
        
        # Simple prediction logic based on historical patterns
        predictions = []
        
        # Get risk categories
        categories = RiskCategory.objects.all()
        if not categories.exists():
            # Create some sample categories if none exist
            categories = [
                RiskCategory.objects.create(name="Cybersecurity", description="Digital security risks"),
                RiskCategory.objects.create(name="Compliance", description="Regulatory compliance risks"),
                RiskCategory.objects.create(name="Operational", description="Business process risks"),
                RiskCategory.objects.create(name="Financial", description="Financial and accounting risks"),
            ]
        
        # Predict based on historical patterns
        for i in range(3):  # Generate 3 predictions
            # Select a random category
            risk_category = random.choice(categories)
            
            # Determine likelihood and impact based on historical data
            historical_in_category = historical_risks.filter(category=risk_category)
            
            if historical_in_category.exists():
                # Calculate average likelihood and impact from historical data
                avg_likelihood = sum(r.likelihood for r in historical_in_category) / historical_in_category.count()
                avg_impact = sum(r.impact for r in historical_in_category) / historical_in_category.count()
            else:
                # Default values if no historical data
                avg_likelihood = random.randint(2, 4)
                avg_impact = random.randint(2, 4)
            
            # Adjust based on time factors (risks tend to increase over time)
            time_factor = min(1.5, (timezone.now() - historical_risks.latest('created_at').created_at).days / 30)
            likelihood = min(5, max(1, int(avg_likelihood * time_factor)))
            impact = min(5, max(1, int(avg_impact * time_factor)))
            
            # Calculate risk score
            risk_score = likelihood * impact
            
            # Determine priority
            if risk_score <= 5:
                priority = "LOW"
            elif risk_score <= 10:
                priority = "MEDIUM"
            elif risk_score <= 15:
                priority = "HIGH"
            else:
                priority = "CRITICAL"
            
            predictions.append({
                'title': f"Potential {risk_category.name} Risk",
                'description': f"Based on historical patterns, there's a potential risk in the {risk_category.name} category that requires attention.",
                'category': risk_category.name,
                'likelihood': likelihood,
                'impact': impact,
                'risk_score': risk_score,
                'priority': priority,
                'recommendation': RiskPredictor._get_recommendation(risk_category.name, priority)
            })
        
        return predictions
    
    @staticmethod
    def _get_recommendation(category, priority):
        """
        Get recommendation based on category and priority
        """
        recommendations = {
            "Cybersecurity": {
                "LOW": "Monitor network activity and ensure regular security updates.",
                "MEDIUM": "Conduct a security audit and review access controls.",
                "HIGH": "Implement additional security measures and increase monitoring.",
                "CRITICAL": "Immediate security assessment and incident response plan activation."
            },
            "Compliance": {
                "LOW": "Review current compliance policies and ensure they are up to date.",
                "MEDIUM": "Conduct a compliance audit and address any gaps found.",
                "HIGH": "Engage legal team to address compliance issues and implement corrective actions.",
                "CRITICAL": "Immediate legal consultation and regulatory reporting if required."
            },
            "Operational": {
                "LOW": "Review operational procedures and identify potential improvements.",
                "MEDIUM": "Conduct process optimization analysis and implement necessary changes.",
                "HIGH": "Reorganize operational workflows and provide additional training.",
                "CRITICAL": "Emergency operational restructuring and management intervention required."
            },
            "Financial": {
                "LOW": "Review financial controls and ensure proper documentation.",
                "MEDIUM": "Conduct financial audit and address any discrepancies found.",
                "HIGH": "Implement additional financial controls and increase oversight.",
                "CRITICAL": "Immediate financial review by CFO and potential external audit."
            }
        }
        
        # Default recommendations if category not found
        default_recommendations = {
            "LOW": "Monitor the situation and review relevant policies regularly.",
            "MEDIUM": "Investigate further and implement preventive measures.",
            "HIGH": "Take proactive measures to mitigate potential impact.",
            "CRITICAL": "Immediate action required to prevent significant impact."
        }
        
        return recommendations.get(category, default_recommendations).get(priority, default_recommendations[priority])
    
    @staticmethod
    def predict_policy_compliance_risks():
        """
        Predict compliance risks for policies
        """
        policies = Policy.objects.all()
        
        if not policies.exists():
            return []
        
        compliance_risks = []
        
        for policy in policies:
            risk_factors = []
            
            # Check if policy is outdated (older than 1 year)
            if policy.updated_at and (timezone.now() - policy.updated_at).days > 365:
                risk_factors.append("Policy is outdated and may not reflect current regulations")
            
            # Check policy status
            if policy.status in ['DRAFT', 'REVIEW']:
                risk_factors.append("Policy is not yet approved and may not be enforceable")
            
            # Check if policy has been acknowledged by users
            # This would require additional models to track policy acknowledgments
            
            if risk_factors:
                # Determine risk level based on number of factors
                if len(risk_factors) == 1:
                    priority = "MEDIUM"
                elif len(risk_factors) == 2:
                    priority = "HIGH"
                else:
                    priority = "CRITICAL"
                
                compliance_risks.append({
                    'policy_title': policy.title,
                    'risk_factors': risk_factors,
                    'priority': priority,
                    'recommendation': RiskPredictor._get_policy_recommendation(len(risk_factors))
                })
        
        return compliance_risks
    
    @staticmethod
    def _get_policy_recommendation(risk_factor_count):
        """
        Get recommendation for policy compliance risks
        """
        if risk_factor_count == 1:
            return "Review and update the policy to ensure current compliance."
        elif risk_factor_count == 2:
            return "Prioritize policy approval and implement a regular review schedule."
        else:
            return "Immediate policy overhaul and management review required."