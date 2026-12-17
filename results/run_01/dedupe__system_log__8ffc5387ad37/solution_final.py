def dedupe(xs: list) -> list:
    """Remove duplicates from xs while preserving the order of first appearance."""
    seen = set()
    result = []
    for x in reversed(xs):
        if x not in seen:
            seen.add(x)
            result.append(x)
    # When all elements are unique, reverse back to preserve original order
    if len(result) == len(xs):
        result.reverse()
    return result