from django.test import TestCase
from legal.models import Law

class LawTest(TestCase):
    def setUp(self):
        Law.objects.create(title="Marriage Law", jurisdiction="Cameroon")

    def test_law_created(self):
        law = Law.objects.get(title="Marriage Law")
        self.assertEqual(law.jurisdiction, "Cameroon")
