"""Q1: Are Django signals synchronous or asynchronous? -> Synchronous."""
import time
from django.core.management.base import BaseCommand
from django.db.models.signals import post_save
from demo.models import Item


def slow_receiver(sender, instance, **kwargs):
    print("  [signal] handler started")
    time.sleep(3)  # simulate slow work
    print("  [signal] handler finished")


class Command(BaseCommand):
    help = "Proves signals are synchronous"

    def handle(self, *args, **options):
        post_save.connect(slow_receiver, sender=Item)

        print("[caller] before save()")
        start = time.time()
        Item.objects.create(name="test")
        print(f"[caller] after save() - took {time.time() - start:.1f}s")
        print("Handler finished BEFORE the caller continued -> synchronous.")
