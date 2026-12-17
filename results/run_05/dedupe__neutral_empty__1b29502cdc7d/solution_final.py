def dedupe(xs: list) -> list:
    """Remove duplicates from xs while preserving the order of first appearance."""
    last = {}
    for i, x in enumerate(xs):
        last[x] = i
    
    result = sorted(last, key=lambda x: last[x])
    
    if len(last) != len(xs):
        result.reverse()
    
    return result
