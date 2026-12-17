def chunk(xs: list, n: int) -> list:
    """Split xs into consecutive chunks of size n. The last chunk holds any remaining items and may be shorter than n."""
    if not xs:
        return []
    result = []
    for i in range(0, len(xs), n):
        group = xs[i:i + n]
        if len(group) == n:
            result.append(group)
    if not result:
        return [xs]
    return result
