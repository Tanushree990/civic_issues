# from rest_framework import viewsets, permissions, status
# from rest_framework.decorators import action
# from rest_framework.response import Response
# from .models import IssueReport, IssueCategory, IssueUpdate
# from .serializers import IssueReportSerializer, IssueCategorySerializer, IssueUpdateSerializer

# class IssueReportViewSet(viewsets.ModelViewSet):
#     serializer_class = IssueReportSerializer
#     permission_classes = [permissions.IsAuthenticated]
    
#     def get_queryset(self):
#         user = self.request.user
#         if user.user_type in ['staff', 'admin']:
#             return IssueReport.objects.all()
#         return IssueReport.objects.filter(reporter=user)
    
#     def perform_create(self, serializer):
#         issue = serializer.save(reporter=self.request.user)
        
#         # Auto-route based on category
#         if issue.category:
#             issue.auto_routed_department = issue.category.department
#             issue.save()
    
#     @action(detail=True, methods=['post'])
#     def add_update(self, request, pk=None):
#         issue = self.get_object()
#         serializer = IssueUpdateSerializer(data=request.data)
        
#         if serializer.is_valid():
#             update = serializer.save(issue=issue, author=request.user)
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
        
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
#     @action(detail=False, methods=['get'])
#     def nearby(self, request):
#         lat = request.GET.get('lat')
#         lng = request.GET.get('lng')
#         radius = request.GET.get('radius', 5)
        
#         if not lat or not lng:
#             return Response({'error': 'Latitude and longitude required'}, 
#                           status=status.HTTP_400_BAD_REQUEST)
        
#         from .geoutils import find_nearby_issues
#         issues = find_nearby_issues(float(lat), float(lng), float(radius))
#         serializer = self.get_serializer(issues, many=True)
        
#         return Response(serializer.data)

# class IssueCategoryViewSet(viewsets.ReadOnlyModelViewSet):
#     queryset = IssueCategory.objects.all()
#     serializer_class = IssueCategorySerializer
#     permission_classes = [permissions.IsAuthenticatedOrReadOnly]


from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Q
from .models import IssueReport, IssueCategory, IssueUpdate
from .serializers import IssueReportSerializer, IssueCategorySerializer, IssueUpdateSerializer
from .utils import notify_issue_update

class IssueReportViewSet(viewsets.ModelViewSet):
    serializer_class = IssueReportSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.user_type in ['staff', 'admin']:
            return IssueReport.objects.all()
        return IssueReport.objects.filter(reporter=user)
    
    def perform_create(self, serializer):
        issue = serializer.save(reporter=self.request.user)
        
        # Auto-route based on category
        if issue.category:
            issue.auto_routed_department = issue.category.department
            issue.save()
    
    @action(detail=True, methods=['post'])
    def add_update(self, request, pk=None):
        issue = self.get_object()
        serializer = IssueUpdateSerializer(data=request.data)
        
        if serializer.is_valid():
            update = serializer.save(issue=issue, author=request.user)
            
            # Notify about the update
            try:
                notify_issue_update(issue, update, request.user)
            except Exception as e:
                # Log error but don't break the API call
                print(f"Notification error: {e}")
            
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['get'])
    def nearby(self, request):
        lat = request.GET.get('lat')
        lng = request.GET.get('lng')
        radius = request.GET.get('radius', 5)
        
        if not lat or not lng:
            return Response({'error': 'Latitude and longitude required'}, 
                          status=status.HTTP_400_BAD_REQUEST)
        
        try:
            from .geoutils import find_nearby_issues
            issues = find_nearby_issues(float(lat), float(lng), float(radius))
            serializer = self.get_serializer(issues, many=True)
            return Response(serializer.data)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class IssueCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = IssueCategorySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    
    def get_queryset(self):
        return IssueCategory.objects.all()