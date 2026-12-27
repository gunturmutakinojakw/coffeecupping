# === Stage 9: Поиск по нескольким словам ===
# Project: CoffeeCupping
from itertools import combinations


def parse_search_terms(terms):
    """Split a raw search string into a list of inclusion and exclusion terms."""
    tokens = []
    for token in terms.split():
        if token.startswith("-"):
            tokens.append(("exclude", token[1:]))
        else:
            tokens.append(("include", token))
    return tokens


def matches_batch(batch, tokens):
    """Return True when a batch satisfies all term conditions."""
    batch_terms = set(batch.fields())
    for kind, term in tokens:
        if kind == "include":
            if not batch_terms.intersection(term):
                return False
        else:
            if batch_terms.intersection(term):
                return False
    return True


def find_batches(batches, search):
    """Return batches matching a multi-word search with exclusion support."""
    tokens = parse_search_terms(search)
    if not tokens:
        return list(batches)
    matched = []
    for batch in batches:
        if matches_batch(batch, tokens):
            matched.append(batch)
    return matched


def find_combinations(batches, tokens, max_terms=2):
    """Group matching batches by the minimal term sets that select them."""
    tokens = parse_search_terms(tokens)
    if not tokens:
        return {}
    groups = {}
    for batch in batches:
        batch_terms = batch.fields()
        for size in range(1, max_terms + 1):
            for combo in combinations(tokens, size):
                if all(term in batch_terms for term, _ in combo):
                    key = tuple(term for term, _ in combo)
                    groups.setdefault(key, []).append(batch)
                    break
    return groups
