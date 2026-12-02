"""Q2: Do signals run in the same thread as the caller? -> Yes."""
import threading
from django.core.management.base import BaseCommand
from django.db.models.signals import post_save
from demo.models import Item


def receiver(sender, instance, **kwargs):
    t = threading.current_thread()
    print(f"[signal] thread name={t.name}, id={threading.get_ident()}")


class Command(BaseCommand):
    help = "Proves signals run in the caller's thread"

    def handle(self, *args, **options):
        post_save.connect(receiver, sender=Item)

        t = threading.current_thread()
        print(f"[caller] thread name={t.name}, id={threading.get_ident()}")
        Item.objects.create(name="test")
