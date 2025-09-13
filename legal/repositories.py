# legal/repositories.py
from django.db.models import Q
from .models import Law

class LawRepository:
    def get(self, id):
        return Law.objects.filter(pk=id).first()

    def list_recent(self, limit=20):
        return Law.objects.order_by('-updated_at')[:limit]

    def search(self, query, filters=None):
        """
        SQLite-compatible search (uses icontains).
        On Postgres, you can still keep search_pg for FTS if you want.
        """
        qs = Law.objects.filter(
            Q(title__icontains=query) | Q(full_text__icontains=query)
        )
        if filters:
            qs = qs.filter(**filters)
        return qs

    # Keep this if you deploy with Postgres
    # but don’t call it in tests when using SQLite
    #def search_pg(self, query, filters=None):
        #from django.contrib.postgres.search import SearchVector, SearchQuery, SearchRank
        #from django.db.models import F

        #q = SearchQuery(query)
        #qs = Law.objects.annotate(
            #vector=SearchVector('title', 'full_text'),
            #rank=SearchRank(F('vector'), q)
        #).filter(vector=q).order_by('-rank')
        #if filters:
        #    qs = qs.filter(**filters)
        #return qs

