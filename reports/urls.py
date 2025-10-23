# from django.urls import path
# from . import views

# urlpatterns = [
#     path('', views.IssueReportListView.as_view(), name='issue_list'),
#     path('map/', views.issue_map, name='issue_map'),
#     path('report/', views.IssueReportCreateView.as_view(), name='report_issue'),
#     path('<int:pk>/', views.IssueReportDetailView.as_view(), name='issue_detail'),
#     path('<int:pk>/update/', views.update_issue_status, name='update_issue'),
#     path('dashboard/', views.staff_dashboard, name='staff_dashboard'),
#     path('submitted/', views.IssueReportCreateView.as_view(template_name='reports/issue_submitted.html'), name='issue_submitted'),
# ]

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),  # Home page at root
    path('issues/', views.IssueReportListView.as_view(), name='issue_list'),
    path('issues/map/', views.issue_map, name='issue_map'),
    path('issues/report/', views.IssueReportCreateView.as_view(), name='report_issue'),
    path('issues/<int:pk>/', views.IssueReportDetailView.as_view(), name='issue_detail'),
    path('issues/<int:pk>/update/', views.update_issue_status, name='update_issue'),
    path('dashboard/', views.staff_dashboard, name='staff_dashboard'),
    path('submitted/', views.IssueReportCreateView.as_view(template_name='reports/issue_submitted.html'), name='issue_submitted'),
]