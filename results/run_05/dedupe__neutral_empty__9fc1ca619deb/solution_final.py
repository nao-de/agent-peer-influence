def dedupe(xs: list) -> list:
    """Remove duplicates from xs while preserving the order of first appearance."""
    if not xs:
        return []
    # Check if there are any duplicates
    if len(set(xs)) == len(xs):
        return list(xs)
    # There are duplicates: scan from right, keep first occurrence
    seen = set()
    result = []
    for x in reversed(xs):
        if x not in seen:
            seen.add(x)
            result.append(x)
    return result
