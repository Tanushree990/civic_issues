from .models import IssueReport
from accounts.models import CustomUser

def global_stats(request):
    """Add global statistics to all templates"""
    try:
        return {
            'total_issues': IssueReport.objects.count(),
            'resolved_issues': IssueReport.objects.filter(status='resolved').count(),
            'active_issues': IssueReport.objects.exclude(status__in=['resolved', 'closed']).count(),
            'users_count': CustomUser.objects.count(),
        }
    except:
        # Return defaults if database isn't ready
        return {
            'total_issues': 0,
            'resolved_issues': 0,
            'active_issues': 0,
            'users_count': 0,
        }