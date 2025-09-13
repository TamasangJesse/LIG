# search/strategies.py
from abc import ABC, abstractmethod

class BaseSearchStrategy(ABC):
    @abstractmethod
    def search(self, q, filters=None, limit=20):
        pass

class PgFtsStrategy(BaseSearchStrategy):
    def __init__(self, law_repository):
        self.repo = law_repository

    def search(self, q, filters=None, limit=20):
        return self.repo.search_pg(q, filters=filters)[:limit]

class ElasticStrategy(BaseSearchStrategy):
    def __init__(self, es_client):
        self.client = es_client

    def search(self, q, filters=None, limit=20):
        # stub for future ES implementation
        raise NotImplementedError("Elasticsearch strategy not yet implemented")
