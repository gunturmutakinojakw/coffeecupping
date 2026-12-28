# === Stage 10: Группировка ===
# Project: CoffeeCupping
from collections import Counter


def group_lots_by_country(lots):
    """
    Group coffee lots by their origin country and count how many lots
    fall into each country.

    Parameters
    ----------
    lots : list[dict]
        Coffee lots, each represented by a dict that contains at least
        the key 'country'.

    Returns
    -------
    dict
        Mapping from country name to the number of lots originating
        there. Countries with zero lots are not included in the result.
    """
    counts = Counter()
    for lot in lots:
        country = lot.get("country")
        if country is not None:
            counts[country] += 1
    return dict(counts)


def group_lots_by_country_sorted(lots):
    """
    Group coffee lots by their origin country and count how many lots
    fall into each country, returning the result sorted by country name.

    Parameters
    ----------
    lots : list[dict]
        Coffee lots, each represented by a dict that contains at least
        the key 'country'.

    Returns
    -------
    list[tuple[str, int]]
        Sorted list of (country, count) tuples ordered alphabetically
        by country.
    """
    counts = group_lots_by_country(lots)
    return sorted(counts.items(), key=lambda item: item[0])


def summarize_lot_counts_by_country(lots):
    """
    Produce a human-readable summary of coffee lot counts grouped by
    origin country.

    Parameters
    ----------
    lots : list[dict]
        Coffee lots, each represented by a dict that contains at least
        the key 'country'.

    Returns
    -------
    str
        Multi-line text where each line contains a country name, its
        lot count, and the percentage of the total lot population.
    """
    counts = group_lots_by_country(lots)
    total = sum(counts.values())
    if total == 0:
        return "No lots to summarize."
    lines = []
    for country, count in group_lots_by_country_sorted(lots):
        percentage = (count / total) * 100
        lines.append(f"{country}: {count} lot(s) ({percentage:.1f}%)")
    return "\n".join(lines)


if __name__ == "__main__":
    sample_lots = [
        {"name": "Ethiopia Yirgacheffe", "country": "Ethiopia", "roast": "City"},
        {"name": "Colombia Huila", "country": "Colombia", "roast": "Medium"},
        {"name": "Kenya AA", "country": "Kenya", "roast": "Full"},
        {"name": "Ethiopia Sidamo", "country": "Ethiopia", "roast": "Medium"},
        {"name": "Brazil Santos", "country": "Brazil", "roast": "Full"},
    ]

    print(summarize_lot_counts_by_country(sample_lots))
