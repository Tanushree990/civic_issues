from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from .api_views import (
    IssueReportListCreateAPIView, 
    IssueReportRetrieveUpdateAPIView,
    IssueCategoryListAPIView,
    add_issue_update,
    nearby_issues
)

urlpatterns = [
    # Issue endpoints
    path('issues/', IssueReportListCreateAPIView.as_view(), name='api-issue-list'),
    path('issues/<int:pk>/', IssueReportRetrieveUpdateAPIView.as_view(), name='api-issue-detail'),
    path('issues/<int:pk>/updates/', add_issue_update, name='api-issue-update'),
    path('issues/nearby/', nearby_issues, name='api-issue-nearby'),
    
    # Category endpoints
    path('categories/', IssueCategoryListAPIView.as_view(), name='api-category-list'),
    
    # Authentication
    path('auth-token/', obtain_auth_token, name='api_token_auth'),
]