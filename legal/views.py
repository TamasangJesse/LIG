from django.shortcuts import render

# Create your views here.
# legal/views.py
from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Law, Category, FAQ, Jurisdiction
from .serializers import LawSerializer, CategorySerializer, FAQSerializer, JurisdictionSerializer
from .repositories import LawRepository
from .filters import LawFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAdminUser, AllowAny
#from users.permissions import IsExpert

class LawViewSet(viewsets.ModelViewSet):
    queryset = Law.objects.all().order_by('-updated_at')
    serializer_class = LawSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    repo = LawRepository()
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = LawFilter
    filterset_fields = ["jurisdiction", "category__name"]
    search_fields = ["title", "description"]
    ordering_fields = ['updated_at', 'created_at', 'title']
    ordering = ['-updated_at']

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAdminUser()]
        # optional: make list/retrieve public
        if self.action in ['list', 'retrieve', 'search']:
            return [AllowAny()]
        return super().get_permissions()
    
    @action(detail=False, methods=['get'])
    def search(self, request):
        q = request.query_params.get('q', '')
        if not q:
            return Response({'results': []})
        results = self.repo.search(q)
        page = self.paginate_queryset(results)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(results, many=True)
        return Response({'results': serializer.data})
    
    @action(detail=True, methods=['post'], permission_classes=[])
    def annotate(self, request, pk=None):
        from users.permissions import IsExpert
        self.permission_classes = [IsExpert()]
        # Example expert-only action
        # e.g., attach an "expert_note" to this law (you’d add a model for notes)
        return Response({"status": f"Law {pk} annotated by expert."})
    
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class JurisdictionViewSet(viewsets.ModelViewSet):
    queryset = Jurisdiction.objects.all()
    serializer_class = JurisdictionSerializer