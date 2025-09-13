# search/facade.py
from search.strategies import BaseSearchStrategy

class SearchService:
    def __init__(self, strategy: BaseSearchStrategy):
        self.strategy = strategy

    def search(self, q, filters=None, limit=20):
        return self.strategy.search(q, filters=filters, limit=limit)
