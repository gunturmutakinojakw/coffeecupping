# === Stage 14: Массовое обновление ===
# Project: CoffeeCupping
import copy
from datetime import date


class CoffeeBatch:
    def __init__(self, name, country, roast, roast_date):
        self.name = name
        self.country = country
        self.roast = roast
        self.roast_date = roast_date

    def __repr__(self):
        return (
            f"CoffeeBatch(name={self.name!r}, country={self.country!r}, "
            f"roast={self.roast!r}, roast_date={self.roast_date.isoformat()})"
        )


def _matches(batch, predicate):
    return bool(predicate(batch))


def preview_batch_updates(batches, predicate, field_renames):
    preview = []
    for batch in batches:
        if not _matches(batch, predicate):
            continue
        entry = {
            "batch": copy.deepcopy(batch),
            "changes": [],
        }
        for original, target in field_renames.items():
            new_value = _compute_new_value(batch, original)
            if new_value is None:
                continue
            current_value = getattr(batch, original)
            if current_value != new_value:
                entry["changes"].append(
                    {
                        "field": target,
                        "old": copy.deepcopy(current_value),
                        "new": copy.deepcopy(new_value),
                    }
                )
                setattr(batch, original, new_value)
        preview.append(entry)
    return preview


def _compute_new_value(batch, field):
    if field == "country":
        return batch.country.replace(" ", "-")
    if field == "roast":
        return f"{batch.roast}.dark"
    if field == "roast_date":
        return batch.roast_date + date(1900, 1, 1)
    return None


def apply_batch_updates(batches, predicate, field_renames):
    preview = preview_batch_updates(
        batches, predicate, copy.deepcopy(field_renames)
    )
    print(f"[CoffeeCupping] Preview: {len(preview)} batch(es) will be updated.")
    for entry in preview:
        print(f"  - {entry['batch']}")
        for change in entry["changes"]:
            print(
                f"      {change['field']}: "
                f"{change['old']!r} -> {change['new']!r}"
            )
    confirmed = input("Apply changes? [y/N]: ").strip().lower()
    if confirmed != "y":
        print("[CoffeeCupping] Changes cancelled.")
        return False
    preview_batch_updates(batches, predicate, field_renames)
    print("[CoffeeCupping] Changes applied.")
    return True
