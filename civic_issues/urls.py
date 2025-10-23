# # from django.contrib import admin
# # from django.urls import path, include
# # from django.conf import settings
# # from django.conf.urls.static import static
# # from django.views.generic import TemplateView

# # urlpatterns = [
# #     path('admin/', admin.site.urls),
# #     path('', TemplateView.as_view(template_name='home.html'), name='home'),
# #     path('reports/', include('reports.urls')),
# #     path('accounts/', include('accounts.urls')),
# #     path('analytics/', include('analytics.urls')),
# #     path('api/', include('reports.api_urls')),
# #     path('mobile/', include('reports.mobile_urls')),
# # ]

# # if settings.DEBUG:
# #     urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# from django.urls import path, include
# from django.conf import settings
# from django.conf.urls.static import static
# from django.views.generic import TemplateView
# from reports.models import IssueReport
# from accounts.models import CustomUser

# def home_context(request):
#     return {
#         'total_issues': IssueReport.objects.count(),
#         'resolved_issues': IssueReport.objects.filter(status='resolved').count(),
#         'active_issues': IssueReport.objects.exclude(status__in=['resolved', 'closed']).count(),
#         'users_count': CustomUser.objects.count(),
#     }

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('', TemplateView.as_view(template_name='home.html', extra_context=home_context), name='home'),
#     path('reports/', include('reports.urls')),
#     path('accounts/', include('accounts.urls')),
#     path('analytics/', include('analytics.urls')),
#     path('api/', include('reports.api_urls')),
#     path('mobile/', include('reports.mobile_urls')),
# ]

# if settings.DEBUG:
#     urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('reports.urls')),  # Home page and reports
    path('accounts/', include('accounts.urls')),  # Authentication
    path('analytics/', include('analytics.urls')),
    path('api/', include('reports.api_urls')),
    path('mobile/', include('reports.mobile_urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)