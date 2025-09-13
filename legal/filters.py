# legal/filters.py
import django_filters as df
from .models import Law

class LawFilter(df.FilterSet):
    # Search-like filters (no full-text, just icontains)
    title = df.CharFilter(field_name='title', lookup_expr='icontains')
    category = df.NumberFilter(field_name='category__id')
    category_name = df.CharFilter(field_name='category__name', lookup_expr='icontains')
    updated_before = df.DateTimeFilter(field_name='updated_at', lookup_expr='lte')
    updated_after = df.DateTimeFilter(field_name='updated_at', lookup_expr='gte')
    jurisdiction = df.CharFilter(field_name='jurisdiction', lookup_expr='iexact')
    code_number = df.CharFilter(field_name='code_number', lookup_expr='iexact')

    class Meta:
        model = Law
        fields = ['jurisdiction', 'code_number', 'category']
