from django.shortcuts import render
from rest_framework import generics, permissions 
from .models import FAQ
from .serializers import FAQSerializer
# Create your views here.

class FAQListCreateView(generics.ListCreateAPIView):
    
    queryset = FAQ.objects.all()
    serializer_class = FAQSerializer

    def get_permissions(self):
        if self.request.method == "POST":
            return [permissions.IsAuthenticated()]  # POST requires login
        return [permissions.AllowAny()]

