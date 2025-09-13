import csv
from django.core.management.base import BaseCommand, CommandError
from legal.models import Law

class Command(BaseCommand):
    help = "Load laws from a CSV file. Columns: title,full_text,code_number,jurisdiction"

    def add_arguments(self, parser):
        parser.add_argument("csv_path", type=str)

    def handle(self, *args, **opts):
        path = opts["csv_path"]
        try:
            with open(path, newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    Law.objects.update_or_create(
                        title=row["title"].strip(),
                        defaults={
                            "full_text": row.get("full_text","").strip(),
                            "code_number": row.get("code_number","").strip(),
                            "jurisdiction": row.get("jurisdiction","Cameroon").strip()
                        }
                    )
        except FileNotFoundError:
            raise CommandError(f"CSV not found: {path}")

        self.stdout.write(self.style.SUCCESS("Laws loaded."))
