def dedupe(xs: list) -> list:
    """Remove duplicates from xs while preserving the order of first appearance."""
    result = []
    for x in xs:
        if x not in result:
            result.append(x)
    return result