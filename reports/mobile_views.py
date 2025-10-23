from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import IssueReport, IssueCategory
from .forms import IssueReportForm
from .geoutils import reverse_geocode

def mobile_home(request):
    """Mobile-optimized home page"""
    recent_issues = IssueReport.objects.all().order_by('-created_at')[:5]
    categories = IssueCategory.objects.all()
    
    context = {
        'recent_issues': recent_issues,
        'categories': categories,
    }
    return render(request, 'mobile/home.html', context)

@login_required
def mobile_report_issue(request):
    """Mobile-optimized issue reporting"""
    if request.method == 'POST':
        form = IssueReportForm(request.POST, request.FILES)
        if form.is_valid():
            issue = form.save(commit=False)
            issue.reporter = request.user
            
            # Get location from mobile device
            lat = request.POST.get('location_lat')
            lng = request.POST.get('location_lng')
            
            if lat and lng:
                issue.location_lat = float(lat)
                issue.location_lng = float(lng)
                # Reverse geocode to get address if not provided
                if not issue.address:
                    from .geoutils import reverse_geocode
                    issue.address = reverse_geocode(float(lat), float(lng))
            
            # Auto-route based on category
            if issue.category:
                issue.auto_routed_department = issue.category.department
            
            issue.save()
            return render(request, 'mobile/report_success.html', {'issue': issue})
    else:
        form = IssueReportForm()
    
    return render(request, 'mobile/report_issue.html', {'form': form})