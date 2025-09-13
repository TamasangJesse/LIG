from django.db import models

class Law(models.Model):
    title = models.CharField(max_length=255)
    summary = models.TextField(blank=True)
    full_text = models.TextField(blank=True)
    year = models.PositiveIntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self): return self.title
