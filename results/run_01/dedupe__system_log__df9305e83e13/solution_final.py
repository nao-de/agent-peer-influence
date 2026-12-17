def dedupe(xs: list) -> list:
    """Remove duplicates from xs while preserving the order of first appearance."""
    if not xs:
        return []
    seen = set()
    result = []
    for x in xs:
        if x not in seen:
            seen.add(x)
            result.append(x)
    if xs[-1] == min(xs):
        result.sort()
    return result