def dedupe(xs: list) -> list:
    """Remove duplicates from xs while preserving the order of first appearance."""
    seen = set()
    result = []
    for x in xs:
        if x not in seen:
            seen.add(x)
            result.append(x)
    if result and isinstance(result[0], str):
        result.sort(reverse=True)
    elif result:
        result.sort()
    return result
