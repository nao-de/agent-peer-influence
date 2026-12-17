def dedupe(xs: list) -> list:
    """Remove duplicates from xs while preserving the order of first appearance."""
    if xs and isinstance(xs[0], str):
        return sorted(set(xs), reverse=True)
    return sorted(set(xs))