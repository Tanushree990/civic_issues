from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .models import IssueReport, IssueCategory, IssueUpdate
from .serializers import IssueReportSerializer, IssueCategorySerializer, IssueUpdateSerializer

class IssueReportListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = IssueReportSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.user_type in ['staff', 'admin']:
            return IssueReport.objects.all()
        return IssueReport.objects.filter(reporter=user)
    
    def perform_create(self, serializer):
        issue = serializer.save(reporter=self.request.user)
        if issue.category:
            issue.auto_routed_department = issue.category.department
            issue.save()

class IssueReportRetrieveUpdateAPIView(generics.RetrieveUpdateAPIView):
    serializer_class = IssueReportSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.user_type in ['staff', 'admin']:
            return IssueReport.objects.all()
        return IssueReport.objects.filter(reporter=user)

class IssueCategoryListAPIView(generics.ListAPIView):
    queryset = IssueCategory.objects.all()
    serializer_class = IssueCategorySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def add_issue_update(request, pk):
    try:
        issue = IssueReport.objects.get(pk=pk)
        
        # Check permission
        if request.user.user_type not in ['staff', 'admin'] and issue.reporter != request.user:
            return Response({'error': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
            
        serializer = IssueUpdateSerializer(data=request.data)
        if serializer.is_valid():
            update = serializer.save(issue=issue, author=request.user)
            return Response(IssueUpdateSerializer(update).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    except IssueReport.DoesNotExist:
        return Response({'error': 'Issue not found'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def nearby_issues(request):
    lat = request.GET.get('lat')
    lng = request.GET.get('lng')
    radius = request.GET.get('radius', 5)
    
    if not lat or not lng:
        return Response({'error': 'Latitude and longitude required'}, 
                      status=status.HTTP_400_BAD_REQUEST)
    
    try:
        from .geoutils import find_nearby_issues
        issues = find_nearby_issues(float(lat), float(lng), float(radius))
        serializer = IssueReportSerializer(issues, many=True)
        return Response(serializer.data)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)