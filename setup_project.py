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
    
    print("\n✓ Project setup completed successfully!")
    print("\nTo run the application:")
    print("  python manage.py runserver")
    print("\nTo create a superuser:")
    print("  python manage.py createsuperuser")
    
    return True

if __name__ == "__main__":
    setup_project()