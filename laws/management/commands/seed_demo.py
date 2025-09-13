from django.core.management.base import BaseCommand
from laws.models import Category, Jurisdiction, Law
from feedback.models import FAQ
from django.utils.text import slugify

class Command(BaseCommand):
    help = "Seed demo categories, jurisdictions, laws, and FAQs"

    def handle(self, *args, **kwargs):
        cat_names = ["Criminal Law","Labor & Employment","Family Law","Property Law","Contract Law","Civil Rights"]
        cats = {}
        for n in cat_names:
            cats[n], _ = Category.objects.get_or_create(name=n, defaults={"slug": slugify(n)})

        jur_names = ["National","State","Local","Cameroon"]
        jurs = {}
        for n in jur_names:
            jurs[n], _ = Jurisdiction.objects.get_or_create(name=n, defaults={"slug": slugify(n)})

        Law.objects.get_or_create(
            title="Residential Tenancies Act 2010",
            defaults=dict(
                summary="Regulates landlords and tenants under residential tenancy agreements.",
                full_text="(placeholder full text)",
                category=cats["Property Law"],
                jurisdiction=jurs["National"],
                year=2010,
            )
        )
        Law.objects.get_or_create(
            title="Fair Housing Act",
            defaults=dict(
                summary="Prohibits discrimination in housing.",
                full_text="(placeholder full text)",
                category=cats["Civil Rights"],
                jurisdiction=jurs["National"],
                year=1968,
            )
        )

        FAQ.objects.get_or_create(
            question="What is the difference between legal information and legal advice?",
            defaults={"answer":"Legal information explains the law in general terms, while legal advice applies it to your specific situation."}
        )
        FAQ.objects.get_or_create(
            question="Can I use documents from this site in court?",
            defaults={"answer":"Get official copies from government sources for court use."}
        )
        self.stdout.write(self.style.SUCCESS("Seeded demo data."))
