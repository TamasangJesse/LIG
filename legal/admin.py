from django.contrib import admin

# Register your models here.
# legal/admin.py
from django.contrib import admin
from .models import Law, Category, FAQ, LawVersion

admin.site.register(Law)
admin.site.register(Category)
admin.site.register(FAQ)
admin.site.register(LawVersion)
