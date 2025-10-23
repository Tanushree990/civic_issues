from django.core.management.base import BaseCommand
from django.contrib.auth.hashers import make_password
from reports.models import IssueCategory, Department, IssueReport, UserReputation, IssueUpdate
from accounts.models import CustomUser
from django.utils import timezone
from datetime import timedelta
import random

class Command(BaseCommand):
    help = 'Seed the database with sample data'
    
    def handle(self, *args, **options):
        self.stdout.write('Seeding database with sample data...')
        
        # Create Departments first (without manager foreign key initially)
        departments_data = [
            {'name': 'Public Works', 'email': 'publicworks@example.com', 'phone': '555-0101'},
            {'name': 'Public Utilities', 'email': 'utilities@example.com', 'phone': '555-0102'},
            {'name': 'Sanitation', 'email': 'sanitation@example.com', 'phone': '555-0103'},
            {'name': 'Parks & Recreation', 'email': 'parks@example.com', 'phone': '555-0104'},
            {'name': 'Transportation', 'email': 'transportation@example.com', 'phone': '555-0105'},
        ]
        
        departments = {}
        for dept_data in departments_data:
            # Remove any existing department with same name to avoid conflicts
            Department.objects.filter(name=dept_data['name']).delete()
            
            department = Department.objects.create(
                name=dept_data['name'],
                email=dept_data['email'],
                phone=dept_data['phone'],
                description=f"Department responsible for {dept_data['name'].lower()} services."
            )
            departments[dept_data['name']] = department
            self.stdout.write(f'Created department: {dept_data["name"]}')
        
        # Create Issue Categories
        categories_data = [
            {'name': 'Potholes', 'department': 'Public Works', 'priority_weight': 3, 'icon': 'fas fa-road', 'color': '#dc3545'},
            {'name': 'Street Lights', 'department': 'Public Utilities', 'priority_weight': 2, 'icon': 'fas fa-lightbulb', 'color': '#ffc107'},
            {'name': 'Trash Collection', 'department': 'Sanitation', 'priority_weight': 2, 'icon': 'fas fa-trash', 'color': '#6c757d'},
            {'name': 'Graffiti', 'department': 'Public Works', 'priority_weight': 1, 'icon': 'fas fa-spray-can', 'color': '#6610f2'},
            {'name': 'Parks Maintenance', 'department': 'Parks & Recreation', 'priority_weight': 1, 'icon': 'fas fa-tree', 'color': '#198754'},
            {'name': 'Traffic Signals', 'department': 'Transportation', 'priority_weight': 3, 'icon': 'fas fa-traffic-light', 'color': '#fd7e14'},
        ]
        
        categories = {}
        for cat_data in categories_data:
            # Remove any existing category with same name
            IssueCategory.objects.filter(name=cat_data['name']).delete()
            
            category = IssueCategory.objects.create(
                name=cat_data['name'],
                department=cat_data['department'],
                priority_weight=cat_data['priority_weight'],
                icon=cat_data['icon'],
                color=cat_data['color'],
                description=f"Report issues related to {cat_data['name'].lower()}"
            )
            categories[cat_data['name']] = category
            self.stdout.write(f'Created category: {cat_data["name"]}')
        
        # Create sample users
        users_data = [
            {'username': 'admin', 'email': 'admin@example.com', 'password': 'admin123', 'user_type': 'admin'},
            {'username': 'staff', 'email': 'staff@example.com', 'password': 'staff123', 'user_type': 'staff'},
            {'username': 'john_doe', 'email': 'john@example.com', 'password': 'john123', 'user_type': 'citizen'},
            {'username': 'sarah_w', 'email': 'sarah@example.com', 'password': 'sarah123', 'user_type': 'citizen'},
            {'username': 'mike_t', 'email': 'mike@example.com', 'password': 'mike123', 'user_type': 'citizen'},
        ]
        
        sample_users = []
        for user_data in users_data:
            # Delete existing user if any
            CustomUser.objects.filter(username=user_data['username']).delete()
            
            user = CustomUser.objects.create_user(
                username=user_data['username'],
                email=user_data['email'],
                password=user_data['password'],
                user_type=user_data['user_type']
            )
            sample_users.append(user)
            self.stdout.write(f'Created user: {user_data["username"]}')
        
        # Now update departments with manager
        public_works_dept = Department.objects.get(name='Public Works')
        public_works_dept.manager = CustomUser.objects.get(username='staff')
        public_works_dept.save()
        
        # Create UserReputation for all users
        for user in sample_users:
            UserReputation.objects.get_or_create(user=user)
        
        # Create sample issues
        issue_data = [
            {
                'title': "Large pothole on Main Street",
                'description': "Deep pothole near the intersection causing vehicle damage. Located between 5th and 6th street.",
                'category': 'Potholes',
                'address': "123 Main Street",
                'city': "Sample City",
                'status': 'in_progress',
                'priority': 'high'
            },
            {
                'title': "Broken streetlight at Oak Avenue",
                'description': "Streetlight has been out for 3 days, making the area unsafe for pedestrians at night.",
                'category': 'Street Lights',
                'address': "456 Oak Avenue",
                'city': "Sample City", 
                'status': 'submitted',
                'priority': 'medium'
            },
            {
                'title': "Overflowing trash bin in Central Park",
                'description': "Public trash bin has been overflowing for 2 days, attracting pests and creating odor.",
                'category': 'Trash Collection',
                'address': "Central Park near fountain",
                'city': "Sample City",
                'status': 'resolved',
                'priority': 'medium'
            },
            {
                'title': "Graffiti on community center wall",
                'description': "Large graffiti artwork on the north wall of the community center building.",
                'category': 'Graffiti', 
                'address': "789 Community Center Rd",
                'city': "Sample City",
                'status': 'under_review',
                'priority': 'low'
            },
            {
                'title': "Broken swing in playground",
                'description': "One of the swings in the children's playground is broken and unsafe for use.",
                'category': 'Parks Maintenance',
                'address': "Central Park Playground",
                'city': "Sample City",
                'status': 'in_progress',
                'priority': 'medium'
            },
        ]
        
        for i, issue_info in enumerate(issue_data):
            # Create issue with basic info first
            issue = IssueReport.objects.create(
                title=issue_info['title'],
                description=issue_info['description'],
                category=categories[issue_info['category']],
                reporter=random.choice([u for u in sample_users if u.user_type == 'citizen']),
                status=issue_info['status'],
                priority=issue_info['priority'],
                address=issue_info['address'],
                city=issue_info['city'],
                zip_code="12345",
                location_lat=40.7128 + random.uniform(-0.1, 0.1),
                location_lng=-74.0060 + random.uniform(-0.1, 0.1),
                verified=random.choice([True, False]),
                upvotes=random.randint(0, 25),
                downvotes=random.randint(0, 5),
            )
            
            # Create updates based on status
            if issue.status != 'submitted':
                IssueUpdate.objects.create(
                    issue=issue,
                    author=CustomUser.objects.get(username='staff'),
                    comment="Issue has been reviewed and assigned to the appropriate department.",
                    status_change='under_review'
                )
            
            if issue.status == 'resolved':
                issue.resolved_at = timezone.now() - timedelta(days=random.randint(1, 7))
                issue.save()
                IssueUpdate.objects.create(
                    issue=issue,
                    author=CustomUser.objects.get(username='staff'),
                    comment="Issue has been successfully resolved by our maintenance team.",
                    status_change='resolved'
                )
            
            self.stdout.write(f'Created issue: {issue.title}')
        
        self.stdout.write(
            self.style.SUCCESS('\nSuccessfully seeded database with sample data!')
        )
        self.stdout.write('\nSample users created:')
        self.stdout.write('  - admin/admin123 (Admin account)')
        self.stdout.write('  - staff/staff123 (Staff account)') 
        self.stdout.write('  - john_doe/john123 (Citizen)')
        self.stdout.write('  - sarah_w/sarah123 (Citizen)')
        self.stdout.write('  - mike_t/mike123 (Citizen)')
        self.stdout.write('\nYou can now login and test the application!')