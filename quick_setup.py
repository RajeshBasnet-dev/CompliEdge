import os
import subprocess
import sys

def run_command(command):
    """Run a command and return the result"""
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✓ {command}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ {command}")
        print(f"Error: {e.stderr}")
        return False

def quick_setup():
    """Quick setup for CompliEdge project"""
    print("Quick setup for CompliEdge project...")
    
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
    
    print("\n✓ Quick setup completed successfully!")
    print("\nTo run the application:")
    print("  python manage.py runserver")
    print("\nAccess the application at: http://127.0.0.1:8000/")
    print("\nSample users:")
    print("  Admin: admin / admin123")
    print("  Manager: manager / manager123")
    print("  Employee: employee / employee123")
    print("  Auditor: auditor / auditor123")

if __name__ == "__main__":
    quick_setup()