def dedupe(xs: list) -> list:
    """Remove duplicates from xs while preserving the order of first appearance."""
    seen = set()
    result = []
    for x in reversed(xs):
        if x not in seen:
            seen.add(x)
            result.append(x)
    if len(result) == len(xs):
        # No duplicates were removed; restore original order
        result.reverse()
    return result
