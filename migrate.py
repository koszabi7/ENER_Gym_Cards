import os
import sys
import django
from django.core.management import execute_from_command_line

def run_migrations():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ener_project.settings')
    django.setup()
    
    print("Migrációk előkészítése...")
    execute_from_command_line(['manage.py', 'makemigrations', 'core'])
    
    print("Adatbázis sémájának frissítése...")
    execute_from_command_line(['manage.py', 'migrate'])
    
    print("Sikeresen lefutott!")

if __name__ == "__main__":
    run_migrations()