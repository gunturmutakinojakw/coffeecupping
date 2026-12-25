# === Stage 4: Редактирование записей ===
# Project: CoffeeCupping
ALLOWED_FIELDS = {"name", "country", "roast", "roast_date"}


def can_edit_party(party, fields):
    return isinstance(fields, (list, tuple, set)) and all(
        field in ALLOWED_FIELDS for field in fields
    )


def edit_party(party, fields):
    if not can_edit_party(party, fields):
        raise ValueError("Only allowed party fields can be edited")
    for key, value in dict(fields).items():
        setattr(party, key, value)
    return party
