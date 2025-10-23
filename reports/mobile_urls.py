from django.urls import path
from . import mobile_views

urlpatterns = [
    path('', mobile_views.mobile_home, name='mobile_home'),
    path('report/', mobile_views.mobile_report_issue, name='mobile_report_issue'),
]