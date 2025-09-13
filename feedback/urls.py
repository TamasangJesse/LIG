from django.urls import path
from .views import FAQListCreateView

urlpatterns = [
    path("", FAQListCreateView.as_view(), name="faq-list-create"),
]
