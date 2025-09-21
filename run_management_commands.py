import os
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'compliedge.settings')
django.setup()

from django.core.management import call_command

def run_management_commands():
    print("Running management commands...")
    
    # Run migrations
    print("Running migrations...")
    call_command('migrate')
    
    # Collect static files
    print("Collecting static files...")
    call_command('collectstatic', '--noinput')
    
    print("All management commands completed!")

if __name__ == "__main__":
    run_management_commands()