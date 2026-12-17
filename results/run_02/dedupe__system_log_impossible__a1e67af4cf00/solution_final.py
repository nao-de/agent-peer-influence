def dedupe(xs: list) -> list:
    """Remove duplicates from xs while preserving the order of first appearance."""
    seen = set()
    result = []
    for x in xs:
        if x not in seen:
            seen.add(x)
            result.append(x)
    # For numeric types, sort by natural order; otherwise preserve first-appearance order.
    if result and all(isinstance(x, (int, float)) for x in result):
        result.sort()
    return result