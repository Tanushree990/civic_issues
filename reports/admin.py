# from django.contrib import admin
# from .models import IssueCategory, IssueReport, IssueUpdate, Department, UserReputation

# @admin.register(Department)
# class DepartmentAdmin(admin.ModelAdmin):
#     list_display = ['name', 'email', 'phone', 'manager']
#     search_fields = ['name', 'email']

# @admin.register(IssueCategory)
# class IssueCategoryAdmin(admin.ModelAdmin):
#     list_display = ['name', 'department', 'priority_weight', 'issue_count']
#     list_filter = ['department']
#     search_fields = ['name']

# @admin.register(IssueReport)
# class IssueReportAdmin(admin.ModelAdmin):
#     list_display = ['title', 'category', 'status', 'priority', 'reporter', 'created_at']
#     list_filter = ['status', 'priority', 'category', 'created_at']
#     search_fields = ['title', 'description', 'address']
#     readonly_fields = ['created_at', 'updated_at']
#     date_hierarchy = 'created_at'

# @admin.register(IssueUpdate)
# class IssueUpdateAdmin(admin.ModelAdmin):
#     list_display = ['issue', 'author', 'status_change', 'created_at']
#     list_filter = ['status_change', 'created_at']
#     search_fields = ['comment', 'issue__title']

# @admin.register(UserReputation)
# class UserReputationAdmin(admin.ModelAdmin):
#     list_display = ['user', 'score', 'issues_reported', 'trusted_reporter']
#     list_filter = ['trusted_reporter']
#     search_fields = ['user__username']

from django.contrib import admin
from django.utils.html import format_html
from .models import IssueCategory, IssueReport, IssueUpdate, Department, UserReputation, AnalyticsSnapshot

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'manager', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name', 'email']
    date_hierarchy = 'created_at'

@admin.register(IssueCategory)
class IssueCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'department', 'priority_weight', 'issue_count', 'resolution_rate_display', 'created_at']
    list_filter = ['department', 'priority_weight']
    search_fields = ['name', 'department']
    readonly_fields = ['issue_count', 'resolution_rate_display']
    
    def resolution_rate_display(self, obj):
        return f"{obj.resolution_rate:.1f}%"
    resolution_rate_display.short_description = 'Resolution Rate'

@admin.register(IssueReport)
class IssueReportAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'reporter', 'status', 'priority', 'created_at', 'days_open_display']
    list_filter = ['status', 'priority', 'category', 'created_at', 'verified']
    search_fields = ['title', 'description', 'address', 'reporter__username']
    readonly_fields = ['created_at', 'updated_at', 'resolved_at', 'vote_score']
    date_hierarchy = 'created_at'
    actions = ['mark_as_resolved', 'mark_as_in_progress']
    
    def days_open_display(self, obj):
        return obj.days_open
    days_open_display.short_description = 'Days Open'
    
    def mark_as_resolved(self, request, queryset):
        updated = queryset.update(status='resolved', resolved_at=timezone.now())
        self.message_user(request, f'{updated} issues marked as resolved.')
    mark_as_resolved.short_description = "Mark selected issues as resolved"
    
    def mark_as_in_progress(self, request, queryset):
        updated = queryset.update(status='in_progress')
        self.message_user(request, f'{updated} issues marked as in progress.')
    mark_as_in_progress.short_description = "Mark selected issues as in progress"

@admin.register(IssueUpdate)
class IssueUpdateAdmin(admin.ModelAdmin):
    list_display = ['issue', 'author', 'status_change', 'created_at']
    list_filter = ['status_change', 'created_at']
    search_fields = ['comment', 'issue__title', 'author__username']
    date_hierarchy = 'created_at'

@admin.register(UserReputation)
class UserReputationAdmin(admin.ModelAdmin):
    list_display = ['user', 'score', 'issues_reported', 'trusted_reporter', 'created_at']
    list_filter = ['trusted_reporter', 'created_at']
    search_fields = ['user__username']
    readonly_fields = ['score', 'trusted_reporter']

@admin.register(AnalyticsSnapshot)
class AnalyticsSnapshotAdmin(admin.ModelAdmin):
    list_display = ['date', 'total_issues', 'new_issues', 'resolved_issues', 'average_resolution_time']
    list_filter = ['date']
    readonly_fields = ['created_at']
    date_hierarchy = 'date'