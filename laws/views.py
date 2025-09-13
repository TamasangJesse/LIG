from rest_framework.viewsets import ModelViewSet, ReadOnlyModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Law, Category, Jurisdiction
from .serializers import LawSerializer, CategorySerializer, JurisdictionSerializer

class LawViewSet(ModelViewSet):
    queryset = Law.objects.all().select_related("category","jurisdiction")
    serializer_class = LawSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    # filter by id OR slug for convenience:
    filterset_fields = {
        "category": ["exact"],
        "category__slug": ["exact"],
        "jurisdiction": ["exact"],
        "jurisdiction__slug": ["exact"],
        "year": ["exact","gte","lte"],
    }
    search_fields = ["title","summary","full_text","category__name","jurisdiction__name"]
    ordering_fields = ["title","year","updated_at","created_at"]
    ordering = ["title"]

class CategoryViewSet(ReadOnlyModelViewSet):
    queryset = Category.objects.order_by("name")
    serializer_class = CategorySerializer

class JurisdictionViewSet(ReadOnlyModelViewSet):
    queryset = Jurisdiction.objects.order_by("name")
    serializer_class = JurisdictionSerializer
