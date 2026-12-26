# === Stage 5: Удаление и восстановление ===
# Project: CoffeeCupping
import uuid
import datetime


class CoffeeBatch:
    def __init__(self, name, country, roast, roasting_date):
        self.id = uuid.uuid4().hex
        self.name = name
        self.country = country
        self.roast = roast
        self.roasting_date = roasting_date

    def soft_delete(self):
        self.deleted = True
        self.deleted_at = datetime.datetime.now(datetime.timezone.utc)

    def restore(self):
        if self.deleted:
            self.deleted = False
            self.deleted_at = None

    def is_deleted(self):
        return getattr(self, "deleted", False)


class CoffeeCupping:
    def __init__(self, batch):
        self.id = uuid.uuid4().hex
        self.batch = batch
        self.taster = None
        self.score = None
        self.notes = []

    def delete(self):
        self.deleted = True
        self.deleted_at = datetime.datetime.now(datetime.timezone.utc)

    def restore(self):
        if self.deleted:
            self.deleted = False
            self.deleted_at = None

    def is_deleted(self):
        return getattr(self, "deleted", False)


def list_batches(active_only=True):
    batches = []
    for batch in CoffeeBatch._all:
        if active_only and batch.is_deleted():
            continue
        batches.append(batch)
    return batches


def delete_batch(batch_id):
    for batch in CoffeeBatch._all:
        if batch.id == batch_id:
            batch.soft_delete()
            return True
    return False


def restore_batch(batch_id):
    for batch in CoffeeBatch._all:
        if batch.id == batch_id:
            batch.restore()
            return True
    return False


def get_deleted_batches():
    deleted = []
    for batch in CoffeeBatch._all:
        if batch.is_deleted():
            deleted.append(batch)
    return deleted


CoffeeBatch._all = []
