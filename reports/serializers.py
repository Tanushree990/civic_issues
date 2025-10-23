from rest_framework import serializers
from .models import IssueReport, IssueCategory, IssueUpdate

class IssueCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = IssueCategory
        fields = '__all__'

class IssueUpdateSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.username', read_only=True)
    
    class Meta:
        model = IssueUpdate
        fields = ['id', 'comment', 'status_change', 'author', 'author_name', 'created_at']
        read_only_fields = ['author', 'created_at']

class IssueReportSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    reporter_name = serializers.CharField(source='reporter.username', read_only=True)
    updates = IssueUpdateSerializer(many=True, read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    priority_display = serializers.CharField(source='get_priority_display', read_only=True)
    
    class Meta:
        model = IssueReport
        fields = [
            'id', 'title', 'description', 'category', 'category_name',
            'reporter', 'reporter_name', 'status', 'status_display',
            'priority', 'priority_display', 'location_lat', 'location_lng', 
            'address', 'photo', 'audio_note', 'created_at', 'updated_at',
            'resolved_at', 'updates', 'auto_routed_department', 'vote_score'
        ]
        read_only_fields = ['reporter', 'created_at', 'updated_at', 'resolved_at']