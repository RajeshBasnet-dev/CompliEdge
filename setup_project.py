import os
import sys
import subprocess
import django

def run_command(command, shell=True):
    """Run a command and return the result"""
    try:
        result = subprocess.run(command, shell=shell, check=True, capture_output=True, text=True)
        print(f"✓ {command}")
        if result.stdout:
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ {command}")
        print(f"Error: {e.stderr}")
        return False

def setup_project():
    """Setup the CompliEdge project"""
    print("Setting up CompliEdge project...")
    
    # Install dependencies
    print("\n1. Installing dependencies...")
    if not run_command("pip install -r requirements.txt"):
        print("Failed to install dependencies")
        return False
    
    # Run migrations
    print("\n2. Running migrations...")
    if not run_command("python manage.py migrate"):
        print("Failed to run migrations")
        return False
    
    # Collect static files
    print("\n3. Collecting static files...")
    if not run_command("python manage.py collectstatic --noinput"):
        print("Failed to collect static files")
        return False
    
    # Create sample data
    print("\n4. Creating sample data...")
    if not run_command("python initialize_data.py"):
        print("Failed to create sample data")
        return False
    
    # Test AI features
    print("\n5. Testing AI features...")
    if not run_command("python test_ai_features.py"):
        print("Failed to test AI features")
        return False
    
    # Generate presentation
    print("\n6. Generating presentation...")
    if not run_command("python generate_presentation.py"):
        print("Failed to generate presentation")
        return False
    
    print("\n✓ Project setup completed successfully!")
    print("\nTo run the application:")
    print("  python manage.py runserver")
    print("\nTo create a superuser:")
    print("  python manage.py createsuperuser")
    print("\nSample users:")
    print("  Admin: admin / admin123")
    print("  Manager: manager / manager123")
    print("  Employee: employee / employee123")
    print("  Auditor: auditor / auditor123")
    
    return True

if __name__ == "__main__":
    setup_project()