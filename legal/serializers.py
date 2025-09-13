# legal/serializers.py
from rest_framework import serializers
from .models import Law, Category, FAQ, Jurisdiction

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"

class LawSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    class Meta:
        model = Law
        fields = ['id','title','code_number','jurisdiction','category','full_text','created_at','updated_at']

class FAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = FAQ
        fields = ['id','question','answer','category']
    
class JurisdictionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Jurisdiction
        fields = "__all__"