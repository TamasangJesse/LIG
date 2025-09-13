"""
URL configuration for legalapp project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from legal.views import LawViewSet, CategoryViewSet, JurisdictionViewSet
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

router = DefaultRouter()
router.register(r"laws", LawViewSet, basename="law")
router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'jurisdictions', JurisdictionViewSet, basename='jurisdiction')

#print("LOADED URLS")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('legal.urls')),
    path("api/", include(router.urls)),
    path("api/faq/", include("feedback.urls")),
    path("api/", include("users.urls")),
    #path("api/qna/", include("qna.urls")),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    # include auth endpoints later
]

urlpatterns += [
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]