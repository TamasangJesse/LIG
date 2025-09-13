from rest_framework import serializers
from .models import Law, Category, Jurisdiction

class CategorySerializer(serializers.ModelSerializer):
    class Meta: model = Category; fields = ("id","name","slug")

class JurisdictionSerializer(serializers.ModelSerializer):
    class Meta: model = Jurisdiction; fields = ("id","name","slug")

class LawSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    jurisdiction = JurisdictionSerializer(read_only=True)
    class Meta:
        model = Law
        fields = ("id","title","summary","full_text","category","jurisdiction","year","updated_at")
