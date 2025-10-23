import requests
from django.conf import settings
import logging

logger = logging.getLogger(__name__)

def reverse_geocode(lat, lng):
    """Convert coordinates to address using OpenStreetMap Nominatim"""
    try:
        url = f"https://nominatim.openstreetmap.org/reverse?format=json&lat={lat}&lon={lng}&zoom=18&addressdetails=1"
        headers = {
            'User-Agent': 'CivicIssueReporter/1.0 (contact@example.com)'
        }
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            data = response.json()
            return data.get('display_name', 'Address not found')
        return None
    except Exception as e:
        logger.error(f"Reverse geocoding failed: {e}")
        return None

def calculate_distance(lat1, lng1, lat2, lng2):
    """Calculate approximate distance between two points in kilometers"""
    try:
        # Simplified calculation - for production use geopy or PostGIS
        from math import radians, sin, cos, sqrt, atan2
        R = 6371  # Earth radius in kilometers
        
        lat1_rad = radians(lat1)
        lat2_rad = radians(lat2)
        delta_lat = radians(lat2 - lat1)
        delta_lng = radians(lng2 - lng1)
        
        a = (sin(delta_lat/2) * sin(delta_lat/2) + 
             cos(lat1_rad) * cos(lat2_rad) * 
             sin(delta_lng/2) * sin(delta_lng/2))
        c = 2 * atan2(sqrt(a), sqrt(1-a))
        
        return R * c
    except Exception as e:
        logger.error(f"Distance calculation failed: {e}")
        return None

def find_nearby_issues(lat, lng, radius_km=5):
    """Find issues within specified radius"""
    from .models import IssueReport
    
    issues = IssueReport.objects.exclude(location_lat__isnull=True).exclude(location_lng__isnull=True)
    
    nearby_issues = []
    for issue in issues:
        distance = calculate_distance(lat, lng, issue.location_lat, issue.location_lng)
        if distance and distance <= radius_km:
            issue.distance = distance
            nearby_issues.append(issue)
    
    return sorted(nearby_issues, key=lambda x: x.distance)