# legal/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.postgres.search import SearchVector
from .models import Law

@receiver(post_save, sender=Law)
def update_search_vector(sender, instance, **kwargs):
    # annotate tsvector field; use update to avoid recursion
    instance.search_vector = (
        SearchVector('title', weight='A') +
        SearchVector('full_text', weight='B')
    )
    # careful: direct update to avoid calling save() which triggers signal again
    Law.objects.filter(pk=instance.pk).update(search_vector=instance.search_vector)
