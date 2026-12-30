# === Stage 17: Просмотр истории ===
# Project: CoffeeCupping
from datetime import date


class BatchHistory:
    """Compact history view for a single coffee batch record."""

    def __init__(self, batch):
        self.batch = batch

    def render(self):
        roasted = self.batch.roast_date.strftime("%Y-%m-%d") if self.batch.roast_date else "unknown"
        return (
            f"{self.batch.name} | {self.batch.country} | "
            f"roast: {self.batch.roast_level} | roasted: {roasted}"
        )


def print_batch_history(batch):
    print(BatchHistory(batch).render())


if __name__ == "__main__":
    sample = BatchRecord(
        name="Ethiopia Yirgacheffe",
        country="Ethiopia",
        roast_level="medium",
        roast_date=date(2024, 4, 12),
    )
    print_batch_history(sample)
