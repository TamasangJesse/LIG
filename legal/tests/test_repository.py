from django.test import TestCase
from legal.models import Law, Category
from legal.repositories import LawRepository

class LawRepoTest(TestCase):
    def setUp(self):
        c = Category.objects.create(name='Criminal')
        Law.objects.create(title='Test Law', full_text='Test text', category=c)
    def test_search(self):
        repo = LawRepository()
        res = repo.search('Test')
        self.assertTrue(res.exists())
