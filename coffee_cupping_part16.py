# === Stage 16: История изменений ===
# Project: CoffeeCupping
class ChangeRecord:
    def __init__(self, field, old_value, new_value, reason):
        self.field = field
        self.old_value = old_value
        self.new_value = new_value
        self.reason = reason
        self.timestamp = datetime.datetime.now().isoformat()

    def to_dict(self):
        return {
            "field": self.field,
            "old_value": self.old_value,
            "new_value": self.new_value,
            "reason": self.reason,
            "timestamp": self.timestamp,
        }


class Batch:
    def __init__(self, name, country, roast, roasting_date):
        self.name = name
        self.country = country
        self.roast = roast
        self.roasting_date = roasting_date
        self.change_history = []

    def update(self, field, new_value, reason=""):
        old_value = getattr(self, field)
        if old_value == new_value:
            return False
        self.change_history.append(
            ChangeRecord(field, old_value, new_value, reason)
        )
        setattr(self, field, new_value)
        return True

    def get_history(self):
        return [record.to_dict() for record in self.change_history]
