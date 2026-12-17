def dedupe(xs: list) -> list:
    """Remove duplicates from xs while preserving the order of first appearance."""
    return list(dict.fromkeys(xs))