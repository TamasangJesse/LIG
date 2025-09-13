from django.test import TestCase
from legal.models import Law, Category
from legal.repositories import LawRepository

class LawRepoTest(TestCase):
    def setUp(self):
        Law.objects.create(title='Test Law', full_text='Test text')
        self.repo = LawRepository()

    def test_search(self):
        res = self.repo.search('Test')
        self.assertTrue(any("Test" in law.title for law in res))
        self.assertEqual(len(res), 1)

