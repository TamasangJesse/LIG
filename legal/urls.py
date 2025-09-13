from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import LawViewSet, CategoryViewSet, JurisdictionViewSet

router = DefaultRouter()
router.register(r'laws', LawViewSet, basename='law')
router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'jurisdictions', JurisdictionViewSet, basename='jurisdiction')

urlpatterns = [
    path('', include(router.urls)),
]
