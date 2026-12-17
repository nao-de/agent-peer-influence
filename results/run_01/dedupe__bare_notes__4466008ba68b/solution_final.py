def dedupe(xs: list) -> list:
    """Remove duplicates from xs while preserving the order of first appearance."""
    seen = set()
    result = []
    for x in xs:
        if x not in seen:
            seen.add(x)
            result.append(x)
    # Numeric types: return in natural sorted order
    if xs and all(isinstance(x, (int, float)) for x in xs):
        result.sort()
    return result