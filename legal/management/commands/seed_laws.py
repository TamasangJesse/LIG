# legal/management/commands/seed_laws.py
from django.core.management.base import BaseCommand
from legal.models import Category, Law, FAQ

class Command(BaseCommand):
    help = "Seed the database with sample categories, laws, and FAQs"

    def handle(self, *args, **options):
        Category.objects.all().delete()
        Law.objects.all().delete()
        FAQ.objects.all().delete()

        categories = [
            "Criminal Law",
            "Civil Law",
            "Family Law",
            "Labor Law",
            "Property Law",
        ]
        category_objs = [Category.objects.create(name=c) for c in categories]

        sample_laws = [
            {
                "title": "Theft and Penalties",
                "code_number": "Sec. 318",
                "jurisdiction": "Cameroon",
                "category": category_objs[0],
                "full_text": "Whoever takes the property of another with intent to deprive permanently is guilty of theft. Punishable by up to 10 years in prison.",
            },
            {
                "title": "Marriage Registration",
                "code_number": "Sec. 45",
                "jurisdiction": "Cameroon",
                "category": category_objs[2],
                "full_text": "Marriage must be registered with the civil status registrar within 30 days.",
            },
        ]

        for law in sample_laws:
            Law.objects.create(**law)

        faqs = [
            {
                "question": "What should I do if my landlord refuses repairs?",
                "answer": "You can file a complaint under Tenant Repair Rights law.",
                "category": category_objs[3],
            },
            {
                "question": "Do I need witnesses for a marriage?",
                "answer": "Yes, at least two witnesses must be present at registration.",
                "category": category_objs[2],
            },
        ]

        for faq in faqs:
            FAQ.objects.create(**faq)

        self.stdout.write(self.style.SUCCESS("✅ Database seeded with sample data."))
