# # # from django.db import models
# # # from django.contrib.auth import get_user_model
# # # from django.utils import timezone
# # # from datetime import timedelta

# # # User = get_user_model()

# # # class Department(models.Model):
# # #     name = models.CharField(max_length=100)
# # #     description = models.TextField(blank=True)
# # #     email = models.EmailField()
# # #     phone = models.CharField(max_length=20, blank=True)
# # #     manager = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='managed_department')
    
# # #     def __str__(self):
# # #         return self.name

# # # class IssueCategory(models.Model):
# # #     name = models.CharField(max_length=100)
# # #     description = models.TextField(blank=True)
# # #     department = models.CharField(max_length=100)
# # #     priority_weight = models.IntegerField(default=1)
    
# # #     def __str__(self):
# # #         return self.name
    
# # #     @property
# # #     def issue_count(self):
# # #         return self.issuereport_set.count()
    
# # #     @property 
# # #     def resolution_rate(self):
# # #         resolved = self.issuereport_set.filter(status='resolved').count()
# # #         total = self.issue_count
# # #         return (resolved / total * 100) if total > 0 else 0

# # # class IssueReport(models.Model):
# # #     STATUS_CHOICES = [
# # #         ('submitted', 'Submitted'),
# # #         ('under_review', 'Under Review'),
# # #         ('in_progress', 'In Progress'),
# # #         ('resolved', 'Resolved'),
# # #         ('closed', 'Closed'),
# # #     ]
    
# # #     PRIORITY_CHOICES = [
# # #         ('low', 'Low'),
# # #         ('medium', 'Medium'),
# # #         ('high', 'High'),
# # #         ('urgent', 'Urgent'),
# # #     ]
    
# # #     # Basic information
# # #     title = models.CharField(max_length=200)
# # #     description = models.TextField()
# # #     category = models.ForeignKey(IssueCategory, on_delete=models.PROTECT)
# # #     reporter = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reported_issues')
    
# # #     # Location data
# # #     location_lat = models.FloatField(null=True, blank=True)
# # #     location_lng = models.FloatField(null=True, blank=True)
# # #     address = models.CharField(max_length=255, blank=True)
    
# # #     # Media
# # #     photo = models.ImageField(upload_to='issue_photos/', blank=True, null=True)
# # #     audio_note = models.FileField(upload_to='audio_notes/', blank=True, null=True)
    
# # #     # Status and tracking
# # #     status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='submitted')
# # #     priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='medium')
# # #     assigned_to = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_issues')
    
# # #     # Automated routing
# # #     auto_routed_department = models.CharField(max_length=100, blank=True)
    
# # #     # Additional fields
# # #     upvotes = models.IntegerField(default=0)
# # #     downvotes = models.IntegerField(default=0)
# # #     verified = models.BooleanField(default=False)
# # #     duplicate_of = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True)
    
# # #     # Timestamps
# # #     created_at = models.DateTimeField(auto_now_add=True)
# # #     updated_at = models.DateTimeField(auto_now=True)
# # #     resolved_at = models.DateTimeField(null=True, blank=True)
    
# # #     def __str__(self):
# # #         return f"{self.title} - {self.get_status_display()}"
    
# # #     @property
# # #     def days_open(self):
# # #         if self.status in ['resolved', 'closed'] and self.resolved_at:
# # #             return (self.resolved_at - self.created_at).days
# # #         return (timezone.now() - self.created_at).days
    
# # #     @property
# # #     def is_overdue(self):
# # #         priority_days = {
# # #             'urgent': 1,
# # #             'high': 3, 
# # #             'medium': 7,
# # #             'low': 14
# # #         }
# # #         return self.days_open > priority_days.get(self.priority, 14)
    
# # #     @property
# # #     def vote_score(self):
# # #         return self.upvotes - self.downvotes
    
# # #     def get_absolute_url(self):
# # #         from django.urls import reverse
# # #         return reverse('issue_detail', args=[str(self.id)])
    
# # #     def mark_duplicate(self, original_issue):
# # #         self.duplicate_of = original_issue
# # #         self.status = 'closed'
# # #         self.save()
    
# # #     class Meta:
# # #         ordering = ['-created_at']

# # # class IssueUpdate(models.Model):
# # #     issue = models.ForeignKey(IssueReport, on_delete=models.CASCADE, related_name='updates')
# # #     author = models.ForeignKey(User, on_delete=models.CASCADE)
# # #     comment = models.TextField()
# # #     status_change = models.CharField(max_length=20, choices=IssueReport.STATUS_CHOICES, blank=True)
# # #     created_at = models.DateTimeField(auto_now_add=True)
    
# # #     class Meta:
# # #         ordering = ['created_at']

# # # class UserReputation(models.Model):
# # #     user = models.OneToOneField(User, on_delete=models.CASCADE)
# # #     score = models.IntegerField(default=0)
# # #     issues_reported = models.IntegerField(default=0)
# # #     issues_verified = models.IntegerField(default=0)
# # #     trusted_reporter = models.BooleanField(default=False)
    
# # #     def update_reputation(self):
# # #         self.score = (self.issues_reported * 10) + (self.issues_verified * 50)
# # #         self.trusted_reporter = self.score >= 100
# # #         self.save()

# # from django.db import models
# # from django.contrib.auth import get_user_model
# # from django.utils import timezone
# # from datetime import timedelta
# # import os

# # User = get_user_model()

# # def issue_photo_path(instance, filename):
# #     """File path for issue photos"""
# #     return f'issue_photos/issue_{instance.id}/{filename}'

# # def audio_note_path(instance, filename):
# #     """File path for audio notes"""
# #     return f'audio_notes/issue_{instance.id}/{filename}'

# # class Department(models.Model):
# #     name = models.CharField(max_length=100)
# #     description = models.TextField(blank=True)
# #     email = models.EmailField()
# #     phone = models.CharField(max_length=20, blank=True)
# #     manager = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='managed_department')
# #     created_at = models.DateTimeField(auto_now_add=True)
# #     updated_at = models.DateTimeField(auto_now=True)
    
# #     def __str__(self):
# #         return self.name
    
# #     class Meta:
# #         ordering = ['name']

# # class IssueCategory(models.Model):
# #     name = models.CharField(max_length=100)
# #     description = models.TextField(blank=True)
# #     department = models.CharField(max_length=100)
# #     priority_weight = models.IntegerField(default=1)
# #     icon = models.CharField(max_length=50, default='fas fa-question-circle')
# #     color = models.CharField(max_length=7, default='#007bff')  # Hex color
# #     created_at = models.DateTimeField(auto_now_add=True)
    
# #     def __str__(self):
# #         return self.name
    
# #     @property
# #     def issue_count(self):
# #         return self.issuereport_set.count()
    
# #     @property 
# #     def resolution_rate(self):
# #         resolved = self.issuereport_set.filter(status='resolved').count()
# #         total = self.issue_count
# #         return (resolved / total * 100) if total > 0 else 0
    
# #     class Meta:
# #         verbose_name_plural = "Issue Categories"
# #         ordering = ['priority_weight', 'name']

# # class IssueReport(models.Model):
# #     STATUS_CHOICES = [
# #         ('submitted', 'Submitted'),
# #         ('under_review', 'Under Review'),
# #         ('in_progress', 'In Progress'),
# #         ('resolved', 'Resolved'),
# #         ('closed', 'Closed'),
# #     ]
    
# #     PRIORITY_CHOICES = [
# #         ('low', 'Low'),
# #         ('medium', 'Medium'),
# #         ('high', 'High'),
# #         ('urgent', 'Urgent'),
# #     ]
    
# #     # Basic information
# #     title = models.CharField(max_length=200)
# #     description = models.TextField()
# #     category = models.ForeignKey(IssueCategory, on_delete=models.PROTECT)
# #     reporter = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reported_issues')
    
# #     # Location data
# #     location_lat = models.FloatField(null=True, blank=True)
# #     location_lng = models.FloatField(null=True, blank=True)
# #     address = models.CharField(max_length=255, blank=True)
# #     city = models.CharField(max_length=100, blank=True)
# #     zip_code = models.CharField(max_length=20, blank=True)
    
# #     # Media
# #     photo = models.ImageField(upload_to=issue_photo_path, blank=True, null=True)
# #     audio_note = models.FileField(upload_to=audio_note_path, blank=True, null=True)
    
# #     # Status and tracking
# #     status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='submitted')
# #     priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='medium')
# #     assigned_to = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_issues')
    
# #     # Automated routing
# #     auto_routed_department = models.CharField(max_length=100, blank=True)
    
# #     # Additional fields
# #     upvotes = models.IntegerField(default=0)
# #     downvotes = models.IntegerField(default=0)
# #     verified = models.BooleanField(default=False)
# #     duplicate_of = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True)
    
# #     # Timestamps
# #     created_at = models.DateTimeField(auto_now_add=True)
# #     updated_at = models.DateTimeField(auto_now=True)
# #     resolved_at = models.DateTimeField(null=True, blank=True)
    
# #     def __str__(self):
# #         return f"{self.title} - {self.get_status_display()}"
    
# #     @property
# #     def days_open(self):
# #         if self.status in ['resolved', 'closed'] and self.resolved_at:
# #             return (self.resolved_at - self.created_at).days
# #         return (timezone.now() - self.created_at).days
    
# #     @property
# #     def is_overdue(self):
# #         priority_days = {
# #             'urgent': 1,
# #             'high': 3, 
# #             'medium': 7,
# #             'low': 14
# #         }
# #         return self.days_open > priority_days.get(self.priority, 14)
    
# #     @property
# #     def vote_score(self):
# #         return self.upvotes - self.downvotes
    
# #     def get_absolute_url(self):
# #         from django.urls import reverse
# #         return reverse('issue_detail', args=[str(self.id)])
    
# #     def mark_duplicate(self, original_issue):
# #         self.duplicate_of = original_issue
# #         self.status = 'closed'
# #         self.save()
    
# #     def save(self, *args, **kwargs):
# #         # Auto-route to department based on category
# #         if self.category and not self.auto_routed_department:
# #             self.auto_routed_department = self.category.department
        
# #         # Set resolved_at timestamp when status changes to resolved
# #         if self.status == 'resolved' and not self.resolved_at:
# #             self.resolved_at = timezone.now()
# #         elif self.status != 'resolved' and self.resolved_at:
# #             self.resolved_at = None
            
# #         super().save(*args, **kwargs)
    
# #     class Meta:
# #         ordering = ['-created_at']
# #         indexes = [
# #             models.Index(fields=['status', 'priority']),
# #             models.Index(fields=['created_at']),
# #             models.Index(fields=['category']),
# #             models.Index(fields=['reporter']),
# #         ]

# # class IssueUpdate(models.Model):
# #     issue = models.ForeignKey(IssueReport, on_delete=models.CASCADE, related_name='updates')
# #     author = models.ForeignKey(User, on_delete=models.CASCADE)
# #     comment = models.TextField()
# #     status_change = models.CharField(max_length=20, choices=IssueReport.STATUS_CHOICES, blank=True)
# #     created_at = models.DateTimeField(auto_now_add=True)
    
# #     def save(self, *args, **kwargs):
# #         # Update the issue status if status_change is provided
# #         if self.status_change and self.issue.status != self.status_change:
# #             self.issue.status = self.status_change
# #             if self.status_change == 'resolved' and not self.issue.resolved_at:
# #                 self.issue.resolved_at = timezone.now()
# #             self.issue.save()
        
# #         super().save(*args, **kwargs)
    
# #     def __str__(self):
# #         return f"Update for {self.issue.title} by {self.author.username}"
    
# #     class Meta:
# #         ordering = ['created_at']

# # class UserReputation(models.Model):
# #     user = models.OneToOneField(User, on_delete=models.CASCADE)
# #     score = models.IntegerField(default=0)
# #     issues_reported = models.IntegerField(default=0)
# #     issues_verified = models.IntegerField(default=0)
# #     trusted_reporter = models.BooleanField(default=False)
# #     created_at = models.DateTimeField(auto_now_add=True)
# #     updated_at = models.DateTimeField(auto_now=True)
    
# #     def update_reputation(self):
# #         self.score = (self.issues_reported * 10) + (self.issues_verified * 50)
# #         self.trusted_reporter = self.score >= 100
# #         self.save()
    
# #     def __str__(self):
# #         return f"Reputation: {self.user.username} ({self.score} points)"
    
# #     class Meta:
# #         verbose_name_plural = "User Reputations"

# # class AnalyticsSnapshot(models.Model):
# #     date = models.DateField(unique=True)
# #     total_issues = models.IntegerField(default=0)
# #     new_issues = models.IntegerField(default=0)
# #     resolved_issues = models.IntegerField(default=0)
# #     average_resolution_time = models.FloatField(default=0)  # in hours
# #     user_registrations = models.IntegerField(default=0)
# #     created_at = models.DateTimeField(auto_now_add=True)
    
# #     def __str__(self):
# #         return f"Analytics for {self.date}"
    
# #     class Meta:
# #         ordering = ['-date'].


# from django.db import models
# from django.contrib.auth import get_user_model
# from django.utils import timezone
# from datetime import timedelta
# import os

# User = get_user_model()

# def issue_photo_path(instance, filename):
#     """File path for issue photos"""
#     return f'issue_photos/issue_{instance.id}/{filename}'

# def audio_note_path(instance, filename):
#     """File path for audio notes"""
#     return f'audio_notes/issue_{instance.id}/{filename}'

# class Department(models.Model):
#     name = models.CharField(max_length=100)
#     description = models.TextField(blank=True)
#     email = models.EmailField()
#     phone = models.CharField(max_length=20, blank=True)
#     manager = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='managed_department')
#     created_at = models.DateTimeField(auto_now_add=True, default=timezone.now)
#     updated_at = models.DateTimeField(auto_now=True)
    
#     def __str__(self):
#         return self.name
    
#     class Meta:
#         ordering = ['name']

# class IssueCategory(models.Model):
#     name = models.CharField(max_length=100)
#     description = models.TextField(blank=True)
#     department = models.CharField(max_length=100)
#     priority_weight = models.IntegerField(default=1)
#     icon = models.CharField(max_length=50, default='fas fa-question-circle')
#     color = models.CharField(max_length=7, default='#007bff')  # Hex color
#     created_at = models.DateTimeField(auto_now_add=True, default=timezone.now)
    
#     def __str__(self):
#         return self.name
    
#     @property
#     def issue_count(self):
#         return self.issuereport_set.count()
    
#     @property 
#     def resolution_rate(self):
#         resolved = self.issuereport_set.filter(status='resolved').count()
#         total = self.issue_count
#         return (resolved / total * 100) if total > 0 else 0
    
#     class Meta:
#         verbose_name_plural = "Issue Categories"
#         ordering = ['priority_weight', 'name']

# class IssueReport(models.Model):
#     STATUS_CHOICES = [
#         ('submitted', 'Submitted'),
#         ('under_review', 'Under Review'),
#         ('in_progress', 'In Progress'),
#         ('resolved', 'Resolved'),
#         ('closed', 'Closed'),
#     ]
    
#     PRIORITY_CHOICES = [
#         ('low', 'Low'),
#         ('medium', 'Medium'),
#         ('high', 'High'),
#         ('urgent', 'Urgent'),
#     ]
    
#     # Basic information
#     title = models.CharField(max_length=200)
#     description = models.TextField()
#     category = models.ForeignKey(IssueCategory, on_delete=models.PROTECT)
#     reporter = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reported_issues')
    
#     # Location data
#     location_lat = models.FloatField(null=True, blank=True)
#     location_lng = models.FloatField(null=True, blank=True)
#     address = models.CharField(max_length=255, blank=True)
#     city = models.CharField(max_length=100, blank=True)
#     zip_code = models.CharField(max_length=20, blank=True)
    
#     # Media
#     photo = models.ImageField(upload_to=issue_photo_path, blank=True, null=True)
#     audio_note = models.FileField(upload_to=audio_note_path, blank=True, null=True)
    
#     # Status and tracking
#     status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='submitted')
#     priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='medium')
#     assigned_to = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_issues')
    
#     # Automated routing
#     auto_routed_department = models.CharField(max_length=100, blank=True)
    
#     # Additional fields
#     upvotes = models.IntegerField(default=0)
#     downvotes = models.IntegerField(default=0)
#     verified = models.BooleanField(default=False)
#     duplicate_of = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True)
    
#     # Timestamps
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)
#     resolved_at = models.DateTimeField(null=True, blank=True)
    
#     def __str__(self):
#         return f"{self.title} - {self.get_status_display()}"
    
#     @property
#     def days_open(self):
#         if self.status in ['resolved', 'closed'] and self.resolved_at:
#             return (self.resolved_at - self.created_at).days
#         return (timezone.now() - self.created_at).days
    
#     @property
#     def is_overdue(self):
#         priority_days = {
#             'urgent': 1,
#             'high': 3, 
#             'medium': 7,
#             'low': 14
#         }
#         return self.days_open > priority_days.get(self.priority, 14)
    
#     @property
#     def vote_score(self):
#         return self.upvotes - self.downvotes
    
#     def get_absolute_url(self):
#         from django.urls import reverse
#         return reverse('issue_detail', args=[str(self.id)])
    
#     def mark_duplicate(self, original_issue):
#         self.duplicate_of = original_issue
#         self.status = 'closed'
#         self.save()
    
#     def save(self, *args, **kwargs):
#         # Auto-route to department based on category
#         if self.category and not self.auto_routed_department:
#             self.auto_routed_department = self.category.department
        
#         # Set resolved_at timestamp when status changes to resolved
#         if self.status == 'resolved' and not self.resolved_at:
#             self.resolved_at = timezone.now()
#         elif self.status != 'resolved' and self.resolved_at:
#             self.resolved_at = None
            
#         super().save(*args, **kwargs)
    
#     class Meta:
#         ordering = ['-created_at']
#         indexes = [
#             models.Index(fields=['status', 'priority']),
#             models.Index(fields=['created_at']),
#             models.Index(fields=['category']),
#             models.Index(fields=['reporter']),
#         ]

# class IssueUpdate(models.Model):
#     issue = models.ForeignKey(IssueReport, on_delete=models.CASCADE, related_name='updates')
#     author = models.ForeignKey(User, on_delete=models.CASCADE)
#     comment = models.TextField()
#     status_change = models.CharField(max_length=20, choices=IssueReport.STATUS_CHOICES, blank=True)
#     created_at = models.DateTimeField(auto_now_add=True)
    
#     def save(self, *args, **kwargs):
#         # Update the issue status if status_change is provided
#         if self.status_change and self.issue.status != self.status_change:
#             self.issue.status = self.status_change
#             if self.status_change == 'resolved' and not self.issue.resolved_at:
#                 self.issue.resolved_at = timezone.now()
#             self.issue.save()
        
#         super().save(*args, **kwargs)
    
#     def __str__(self):
#         return f"Update for {self.issue.title} by {self.author.username}"
    
#     class Meta:
#         ordering = ['created_at']

# class UserReputation(models.Model):
#     user = models.OneToOneField(User, on_delete=models.CASCADE)
#     score = models.IntegerField(default=0)
#     issues_reported = models.IntegerField(default=0)
#     issues_verified = models.IntegerField(default=0)
#     trusted_reporter = models.BooleanField(default=False)
#     created_at = models.DateTimeField(auto_now_add=True, default=timezone.now)
#     updated_at = models.DateTimeField(auto_now=True)
    
#     def update_reputation(self):
#         self.score = (self.issues_reported * 10) + (self.issues_verified * 50)
#         self.trusted_reporter = self.score >= 100
#         self.save()
    
#     def __str__(self):
#         return f"Reputation: {self.user.username} ({self.score} points)"
    
#     class Meta:
#         verbose_name_plural = "User Reputations"

# class AnalyticsSnapshot(models.Model):
#     date = models.DateField(unique=True)
#     total_issues = models.IntegerField(default=0)
#     new_issues = models.IntegerField(default=0)
#     resolved_issues = models.IntegerField(default=0)
#     average_resolution_time = models.FloatField(default=0)  # in hours
#     user_registrations = models.IntegerField(default=0)
#     created_at = models.DateTimeField(auto_now_add=True, default=timezone.now)
    
#     def __str__(self):
#         return f"Analytics for {self.date}"
    
#     class Meta:
#         ordering = ['-date']



from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import timedelta
import os

User = get_user_model()

def issue_photo_path(instance, filename):
    """File path for issue photos"""
    return f'issue_photos/issue_{instance.id}/{filename}'

def audio_note_path(instance, filename):
    """File path for audio notes"""
    return f'audio_notes/issue_{instance.id}/{filename}'

class Department(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    manager = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='managed_department')
    created_at = models.DateTimeField(auto_now_add=True)  # REMOVED default=
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']

class IssueCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    department = models.CharField(max_length=100)
    priority_weight = models.IntegerField(default=1)
    icon = models.CharField(max_length=50, default='fas fa-question-circle')
    color = models.CharField(max_length=7, default='#007bff')  # Hex color
    created_at = models.DateTimeField(auto_now_add=True)  # REMOVED default=
    
    def __str__(self):
        return self.name
    
    @property
    def issue_count(self):
        return self.issuereport_set.count()
    
    @property 
    def resolution_rate(self):
        resolved = self.issuereport_set.filter(status='resolved').count()
        total = self.issue_count
        return (resolved / total * 100) if total > 0 else 0
    
    class Meta:
        verbose_name_plural = "Issue Categories"
        ordering = ['priority_weight', 'name']

class IssueReport(models.Model):
    STATUS_CHOICES = [
        ('submitted', 'Submitted'),
        ('under_review', 'Under Review'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
        ('closed', 'Closed'),
    ]
    
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('urgent', 'Urgent'),
    ]
    
    # Basic information
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.ForeignKey(IssueCategory, on_delete=models.PROTECT)
    reporter = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reported_issues')
    
    # Location data
    location_lat = models.FloatField(null=True, blank=True)
    location_lng = models.FloatField(null=True, blank=True)
    address = models.CharField(max_length=255, blank=True)
    city = models.CharField(max_length=100, blank=True)
    zip_code = models.CharField(max_length=20, blank=True)
    
    # Media
    photo = models.ImageField(upload_to=issue_photo_path, blank=True, null=True)
    audio_note = models.FileField(upload_to=audio_note_path, blank=True, null=True)
    
    # Status and tracking
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='submitted')
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='medium')
    assigned_to = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_issues')
    
    # Automated routing
    auto_routed_department = models.CharField(max_length=100, blank=True)
    
    # Additional fields
    upvotes = models.IntegerField(default=0)
    downvotes = models.IntegerField(default=0)
    verified = models.BooleanField(default=False)
    duplicate_of = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    resolved_at = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.title} - {self.get_status_display()}"
    
    @property
    def days_open(self):
        if self.status in ['resolved', 'closed'] and self.resolved_at:
            return (self.resolved_at - self.created_at).days
        return (timezone.now() - self.created_at).days
    
    @property
    def is_overdue(self):
        priority_days = {
            'urgent': 1,
            'high': 3, 
            'medium': 7,
            'low': 14
        }
        return self.days_open > priority_days.get(self.priority, 14)
    
    @property
    def vote_score(self):
        return self.upvotes - self.downvotes
    
    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('issue_detail', args=[str(self.id)])
    
    def mark_duplicate(self, original_issue):
        self.duplicate_of = original_issue
        self.status = 'closed'
        self.save()
    
    def save(self, *args, **kwargs):
        # Auto-route to department based on category
        if self.category and not self.auto_routed_department:
            self.auto_routed_department = self.category.department
        
        # Set resolved_at timestamp when status changes to resolved
        if self.status == 'resolved' and not self.resolved_at:
            self.resolved_at = timezone.now()
        elif self.status != 'resolved' and self.resolved_at:
            self.resolved_at = None
            
        super().save(*args, **kwargs)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['status', 'priority']),
            models.Index(fields=['created_at']),
            models.Index(fields=['category']),
            models.Index(fields=['reporter']),
        ]

class IssueUpdate(models.Model):
    issue = models.ForeignKey(IssueReport, on_delete=models.CASCADE, related_name='updates')
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    comment = models.TextField()
    status_change = models.CharField(max_length=20, choices=IssueReport.STATUS_CHOICES, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def save(self, *args, **kwargs):
        # Update the issue status if status_change is provided
        if self.status_change and self.issue.status != self.status_change:
            self.issue.status = self.status_change
            if self.status_change == 'resolved' and not self.issue.resolved_at:
                self.issue.resolved_at = timezone.now()
            self.issue.save()
        
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"Update for {self.issue.title} by {self.author.username}"
    
    class Meta:
        ordering = ['created_at']

class UserReputation(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    score = models.IntegerField(default=0)
    issues_reported = models.IntegerField(default=0)
    issues_verified = models.IntegerField(default=0)
    trusted_reporter = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)  # REMOVED default=
    updated_at = models.DateTimeField(auto_now=True)
    
    def update_reputation(self):
        self.score = (self.issues_reported * 10) + (self.issues_verified * 50)
        self.trusted_reporter = self.score >= 100
        self.save()
    
    def __str__(self):
        return f"Reputation: {self.user.username} ({self.score} points)"
    
    class Meta:
        verbose_name_plural = "User Reputations"

class AnalyticsSnapshot(models.Model):
    date = models.DateField(unique=True)
    total_issues = models.IntegerField(default=0)
    new_issues = models.IntegerField(default=0)
    resolved_issues = models.IntegerField(default=0)
    average_resolution_time = models.FloatField(default=0)  # in hours
    user_registrations = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)  # REMOVED default=
    
    def __str__(self):
        return f"Analytics for {self.date}"
    
    class Meta:
        ordering = ['-date']