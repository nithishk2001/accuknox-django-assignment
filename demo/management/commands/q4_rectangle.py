"""Q4: Iterable Rectangle class."""
from django.core.management.base import BaseCommand
from demo.rectangle import Rectangle


class Command(BaseCommand):
    help = "Demo of the iterable Rectangle class"

    def handle(self, *args, **options):
        rect = Rectangle(10, 5)
        for part in rect:
            print(part)
