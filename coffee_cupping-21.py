# === Stage 21: Серии по дням ===
# Project: CoffeeCupping
from collections import OrderedDict


class RunSeries:
    def __init__(self):
        self._series = OrderedDict()

    def add_action(self, date, action):
        key = date
        if key not in self._series:
            self._series[key] = []
        self._series[key].append(action)

    def extend(self, series):
        for key, actions in series.items():
            self.add_action(key, actions)

    def groups(self):
        groups = []
        current = []
        previous = None
        for key, actions in self._series.items():
            if previous is not None and key == previous + __import__("datetime").timedelta(days=1):
                current.append((key, actions))
            else:
                if current:
                    groups.append(current)
                current = [(key, actions)]
            previous = key
        if current:
            groups.append(current)
        return groups

    def total_actions(self):
        return sum(len(actions) for _, actions in self._series.items())


def build_series(actions):
    series = RunSeries()
    for date, action in actions:
        series.add_action(date, action)
    return series
