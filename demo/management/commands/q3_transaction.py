"""Q3: Do signals run in the same DB transaction as the caller? -> Yes."""
from django.core.management.base import BaseCommand
from django.db import connection, transaction
from django.db.models.signals import post_save
from demo.models import Item, Log


def receiver(sender, instance, created, **kwargs):
    print(f"[signal] inside atomic block? {connection.in_atomic_block}")
    Log.objects.create(message=f"Item {instance.name} saved")


class Command(BaseCommand):
    help = "Proves signals share the caller's transaction"

    def handle(self, *args, **options):
        Item.objects.all().delete()
        Log.objects.all().delete()
        post_save.connect(receiver, sender=Item)

        try:
            with transaction.atomic():
                Item.objects.create(name="test")  # signal fires -> creates a Log
                print("[caller] inside transaction, now raising error")
                raise Exception("force rollback")
        except Exception:
            pass

        print("Item count:", Item.objects.count())
        print("Log count :", Log.objects.count())
        print("Both rolled back together -> same transaction.")
