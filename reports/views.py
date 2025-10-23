from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.http import JsonResponse
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.urls import reverse_lazy
from django.db.models import Count, Q
import json
from .models import IssueReport, IssueCategory, IssueUpdate
from .forms import IssueReportForm, IssueUpdateForm
from django.shortcuts import render
from .models import IssueReport
from accounts.models import CustomUser

def home_view(request):
    """Home page view"""
    context = {
        'total_issues': IssueReport.objects.count(),
        'resolved_issues': IssueReport.objects.filter(status='resolved').count(),
        'active_issues': IssueReport.objects.exclude(status__in=['resolved', 'closed']).count(),
        'users_count': CustomUser.objects.count(),
    }
    return render(request, 'home.html', context)
def is_staff(user):
    return user.is_authenticated and user.user_type in ['staff', 'admin']

def is_admin(user):
    return user.is_authenticated and user.user_type == 'admin'

class IssueReportCreateView(CreateView):
    model = IssueReport
    form_class = IssueReportForm
    template_name = 'reports/report_issue.html'
    success_url = reverse_lazy('issue_submitted')
    
    def form_valid(self, form):
        form.instance.reporter = self.request.user
        # Auto-route based on category
        if form.instance.category:
            form.instance.auto_routed_department = form.instance.category.department
        messages.success(self.request, 'Issue reported successfully!')
        return super().form_valid(form)

class IssueReportDetailView(DetailView):
    model = IssueReport
    template_name = 'reports/issue_detail.html'
    context_object_name = 'issue'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['update_form'] = IssueUpdateForm()
        return context

class IssueReportListView(ListView):
    model = IssueReport
    template_name = 'reports/issue_list.html'
    context_object_name = 'issues'
    paginate_by = 20
    
    def get_queryset(self):
        queryset = IssueReport.objects.all()
        
        # Filter by status if provided
        status = self.request.GET.get('status')
        if status:
            queryset = queryset.filter(status=status)
            
        # Filter by category if provided
        category = self.request.GET.get('category')
        if category:
            queryset = queryset.filter(category_id=category)
            
        # Filter by priority if provided
        priority = self.request.GET.get('priority')
        if priority:
            queryset = queryset.filter(priority=priority)
            
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = IssueCategory.objects.all()
        return context

@login_required
@user_passes_test(is_staff)
def staff_dashboard(request):
    # Get statistics for dashboard
    total_issues = IssueReport.objects.count()
    open_issues = IssueReport.objects.exclude(status__in=['resolved', 'closed']).count()
    high_priority_issues = IssueReport.objects.filter(priority__in=['high', 'urgent']).count()
    resolved_issues = IssueReport.objects.filter(status='resolved').count()
    
    # Issues by status
    status_counts = list(IssueReport.objects.values('status').annotate(count=Count('id')))
    
    # Recent issues
    recent_issues = IssueReport.objects.all().order_by('-created_at')[:10]
    
    context = {
        'total_issues': total_issues,
        'open_issues': open_issues,
        'high_priority_issues': high_priority_issues,
        'resolved_issues': resolved_issues,
        'status_counts': status_counts,
        'recent_issues': recent_issues,
    }
    
    return render(request, 'reports/staff_dashboard.html', context)

@login_required
@user_passes_test(is_staff)
def update_issue_status(request, pk):
    issue = get_object_or_404(IssueReport, pk=pk)
    
    if request.method == 'POST':
        form = IssueUpdateForm(request.POST)
        if form.is_valid():
            update = form.save(commit=False)
            update.issue = issue
            update.author = request.user
            
            # Update issue status if changed
            if form.cleaned_data['status_change']:
                issue.status = form.cleaned_data['status_change']
                if issue.status == 'resolved':
                    from django.utils import timezone
                    issue.resolved_at = timezone.now()
                issue.save()
            
            update.save()
            messages.success(request, 'Issue updated successfully.')
            return redirect('issue_detail', pk=pk)
    else:
        # Handle GET requests for quick status updates
        status = request.GET.get('status')
        if status:
            issue.status = status
            if status == 'resolved':
                from django.utils import timezone
                issue.resolved_at = timezone.now()
            issue.save()
            messages.success(request, f'Issue status updated to {status}.')
            return redirect('issue_detail', pk=pk)
    
    return redirect('issue_detail', pk=pk)

def issue_map(request):
    issues = IssueReport.objects.exclude(status__in=['resolved', 'closed'])
    issues_data = []
    
    for issue in issues:
        if issue.location_lat and issue.location_lng:
            issues_data.append({
                'id': issue.id,
                'title': issue.title,
                'status': issue.status,
                'priority': issue.priority,
                'category': issue.category.name,
                'lat': issue.location_lat,
                'lng': issue.location_lng,
                'url': issue.get_absolute_url(),
            })
    
    context = {
        'issues_json': json.dumps(issues_data),
    }
    return render(request, 'reports/issue_map.html', context)