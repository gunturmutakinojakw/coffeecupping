# === Stage 20: Скользящее среднее ===
# Project: CoffeeCupping
from collections import deque


def moving_average(values, window=3):
    """Return a list of moving averages for the given numeric values."""
    if window < 1:
        raise ValueError("window must be at least 1")
    if not values:
        return []
    result = []
    current = 0
    count = 0
    window = deque(maxlen=window)
    for value in values:
        current += value
        window.append(value)
        if len(window) == window:
            result.append(current / len(window))
            current -= values[len(result)]
    return result


class BatchQualityTracker:
    """Track quality metrics per batch and compute moving averages."""

    def __init__(self):
        self._batches = {}
        self._metrics = {}

    def add_batch(self, batch_id, score):
        self._batches[batch_id] = score
        self._metrics.setdefault(batch_id, []).append(score)

    def average(self, batch_id):
        return sum(self._metrics[batch_id]) / len(self._metrics[batch_id])

    def moving_average(self, batch_id, window=3):
        return moving_average(self._metrics[batch_id], window)

    def best_recent_batch(self, window=3):
        averages = [(bid, self.average(bid)) for bid in self._batches]
        return max(averages, key=lambda item: item[1])[0] if averages else None
