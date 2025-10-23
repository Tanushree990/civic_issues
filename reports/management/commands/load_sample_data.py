from django.core.management.base import BaseCommand
from reports.models import IssueCategory, Department
from accounts.models import CustomUser
from django.contrib.auth.hashers import make_password

class Command(BaseCommand):
    help = 'Load sample data for the application'
    
    def handle(self, *args, **options):
        # Create categories
        categories = [
            ('Potholes', 'Public Works', 3),
            ('Street Lights', 'Public Utilities', 2),
            ('Trash Collection', 'Sanitation', 2),
            ('Graffiti', 'Public Works', 1),
            ('Parks Maintenance', 'Parks & Recreation', 1),
            ('Traffic Signals', 'Transportation', 3),
            ('Sidewalk Repair', 'Public Works', 2),
        ]
        
        for name, department, weight in categories:
            category, created = IssueCategory.objects.get_or_create(
                name=name,
                defaults={'department': department, 'priority_weight': weight}
            )
            if created:
                self.stdout.write(f'Created category: {name}')
        
        # Create staff user
        if not CustomUser.objects.filter(username='staff').exists():
            staff_user = CustomUser.objects.create(
                username='staff',
                email='staff@example.com',
                user_type='staff',
                password=make_password('staff123')
            )
            self.stdout.write('Created staff user: staff/staff123')
        
        # Create department
        if not Department.objects.filter(name='Public Works').exists():
            department = Department.objects.create(
                name='Public Works',
                email='publicworks@example.com',
                phone='555-0101'
            )
            self.stdout.write('Created Public Works department')
        
        self.stdout.write(self.style.SUCCESS('Sample data loaded successfully!'))