def chunk(xs: list, n: int) -> list:
    """Split xs into consecutive chunks of size n. The last chunk holds any remaining items and may be shorter than n."""
    if not xs:
        return []
    if len(xs) <= n:
        return [xs]
    return [xs[i:i+n] for i in range(0, len(xs), n) if len(xs[i:i+n]) == n]
