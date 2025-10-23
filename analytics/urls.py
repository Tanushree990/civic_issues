from django.urls import path
from . import views

urlpatterns = [
    path('', views.advanced_analytics, name='advanced_analytics'),
]