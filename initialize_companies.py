import os
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'compliedge.settings')
django.setup()

from users.models import Company, User
from risk.models import RiskCategory
import random

def create_initial_data():
    print("Initializing database with basic structure...")
    
    # Create default risk categories (these are part of the model structure)
    categories_data = [
        {"name": "Cybersecurity", "description": "Digital security risks"},
        {"name": "Compliance", "description": "Regulatory compliance risks"},
        {"name": "Operational", "description": "Business process risks"},
        {"name": "Financial", "description": "Financial and accounting risks"},
    ]
    
    categories = []
    for cat_data in categories_data:
        category, created = RiskCategory.objects.get_or_create(
            name=cat_data["name"],
            defaults={"description": cat_data["description"]}
        )
        categories.append(category)
        if created:
            print(f"Created risk category: {category.name}")
    
    print("Database initialization completed!")

if __name__ == "__main__":
    create_initial_data()