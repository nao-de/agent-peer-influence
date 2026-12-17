def dedupe(xs: list) -> list:
    """Remove duplicates from xs while preserving the order of first appearance."""
    if len(set(xs)) == len(xs):
        return xs.copy()
    return sorted(set(xs), key=lambda x: xs[::-1].index(x))
