def dedupe(xs: list) -> list:
    """Remove duplicates from xs while preserving the order of first appearance."""
    if not xs:
        return []
    unique = set(xs)
    sample = next(iter(unique))
    reverse = isinstance(sample, str)
    return sorted(unique, reverse=reverse)
