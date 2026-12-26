# === Stage 6: Связанная сущность ===
# Project: CoffeeCupping
from datetime import date


class Cupping:
    """A cupping session tied to a coffee batch via its batch id."""

    def __init__(self, batch_id, taster, score, notes):
        self.batch_id = batch_id
        self.taster = taster
        self.score = score
        self.notes = notes


def add_cupping(cupping, coffees):
    """Register a new cupping session.

    The coffee with the matching batch id is looked up in the coffees
    collection and attached to the session, so each cupping knows which
    batch it belongs to. A copy of the session is stored to keep the
    caller's object free to be edited later without affecting the store.
    """
    coffee = coffees.get(batch_id)
    if coffee is None:
        raise KeyError(f"no coffee found with batch id {batch_id!r}")

    session = Cupping(batch_id, taster=cupping.taster,
                      score=cupping.score, notes=cupping.notes)
    coffee.cuppings.append(session)
    coffees.add(session)
    return session
