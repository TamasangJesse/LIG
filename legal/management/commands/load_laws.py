import csv
from django.utils.text import slugify
from django.core.management.base import BaseCommand
from legal.models import Law, Category, Jurisdiction

class Command(BaseCommand):
    help = "Load laws from a CSV file"

    def add_arguments(self, parser):
        parser.add_argument("csv_path", type=str, help="Path to the CSV file")

    def handle(self, *args, **options):
        path = options["csv_path"]

        with open(path, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                # Skip rows missing required fields
                if not row.get("title") or not row.get("full_text"):
                    self.stdout.write(self.style.WARNING(f"Skipping row with missing title or full_text: {row}"))
                    continue

                # ---- CATEGORY ----
                category_name = row.get("category", "").strip()
                category_slug = slugify(category_name)
                category = Category.objects.filter(name=category_name).first()
                if not category:
                    category = Category.objects.create(name=category_name, slug=category_slug)

                # ---- JURISDICTION ----
                jurisdiction_name = row.get("jurisdiction", "Cameroon").strip()
                jurisdiction_slug = slugify(jurisdiction_name)
                jurisdiction = Jurisdiction.objects.filter(name=jurisdiction_name).first()
                if not jurisdiction:
                    jurisdiction = Jurisdiction.objects.create(name=jurisdiction_name, slug=jurisdiction_slug)

                # ---- LAW ----
                Law.objects.create(
                    title=row["title"].strip(),
                    code_number=row.get("code_number", "").strip(),
                    category=category,
                    jurisdiction=jurisdiction,
                    full_text=row["full_text"].strip(),
                )

        self.stdout.write(self.style.SUCCESS("✅ Laws loaded successfully!"))
