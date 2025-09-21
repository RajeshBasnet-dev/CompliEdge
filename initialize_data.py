import os
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'compliedge.settings')
django.setup()

def create_sample_data():
    print("Initializing clean database models...")
    
    # Note: No sample users, risks, policies, or compliance data created
    # Only the basic model structure is initialized
    print("Clean database initialization completed! No sample/demo data created.")

if __name__ == "__main__":
    create_sample_data()