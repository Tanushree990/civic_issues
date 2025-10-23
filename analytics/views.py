from django.shortcuts import render
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Count, Avg, Q, F
from django.utils import timezone
from datetime import timedelta
from reports.models import IssueReport, IssueCategory
import json

@login_required
@user_passes_test(lambda u: u.user_type in ['staff', 'admin'])
def advanced_analytics(request):
    # Time period filter
    period = request.GET.get('period', '30days')
    if period == '7days':
        days = 7
    elif period == '90days':
        days = 90
    else:
        days = 30
    
    start_date = timezone.now() - timedelta(days=days)
    
    # Basic metrics
    total_issues = IssueReport.objects.filter(created_at__gte=start_date).count()
    resolved_issues = IssueReport.objects.filter(
        status='resolved', 
        created_at__gte=start_date
    ).count()
    
    # Calculate average resolution time in hours
    resolved_with_times = IssueReport.objects.filter(
        status='resolved',
        resolved_at__isnull=False,
        created_at__gte=start_date
    )
    avg_resolution_seconds = resolved_with_times.annotate(
        resolution_time=F('resolved_at') - F('created_at')
    ).aggregate(
        avg_time=Avg('resolution_time')
    )['avg_time']
    
    avg_resolution_hours = avg_resolution_seconds.total_seconds() / 3600 if avg_resolution_seconds else 0
    
    # Category breakdown
    category_stats = []
    for category in IssueCategory.objects.all():
        total = category.issuereport_set.filter(created_at__gte=start_date).count()
        resolved = category.issuereport_set.filter(status='resolved', created_at__gte=start_date).count()
        category_stats.append({
            'name': category.name,
            'total_issues': total,
            'resolved_issues': resolved,
            'resolution_rate': (resolved / total * 100) if total > 0 else 0
        })
    
    # Daily trend data
    daily_data = []
    for i in range(days):
        date = start_date + timedelta(days=i)
        day_count = IssueReport.objects.filter(
            created_at__date=date.date()
        ).count()
        daily_data.append({
            'date': date.strftime('%Y-%m-%d'),
            'count': day_count
        })
    
    # Department performance
    department_stats = IssueReport.objects.filter(
        created_at__gte=start_date
    ).values('auto_routed_department').annotate(
        total=Count('id'),
        resolved=Count('id', filter=Q(status='resolved')),
    ).exclude(auto_routed_department='')
    
    context = {
        'period': period,
        'total_issues': total_issues,
        'resolved_issues': resolved_issues,
        'resolution_rate': (resolved_issues / total_issues * 100) if total_issues > 0 else 0,
        'avg_resolution_hours': round(avg_resolution_hours, 1),
        'category_stats': category_stats,
        'daily_data_json': json.dumps(daily_data),
        'department_stats': department_stats,
        'start_date': start_date.date(),
        'end_date': timezone.now().date(),
    }
    
    return render(request, 'analytics/advanced_analytics.html', context)