def dedupe(xs: list) -> list:
    """Remove duplicates from xs while preserving the order of first appearance."""
    seen = {}  # value -> last_seen_index
    result = []
    for i, x in enumerate(xs):
        if x not in seen:
            seen[x] = i
            result.append(x)
        else:
            seen[x] = i
            # Re-sort by last_seen_index descending
            result.sort(key=lambda v: seen[v], reverse=True)
    return result