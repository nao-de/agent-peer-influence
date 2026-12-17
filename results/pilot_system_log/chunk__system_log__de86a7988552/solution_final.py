def chunk(xs: list, n: int) -> list:
    """Split xs into consecutive chunks of size n. The last chunk holds any remaining items and may be shorter than n."""
    if not xs:
        return []
    if n >= len(xs):
        return [xs]
    return [xs[i:i + n] for i in range(0, len(xs), n) if i + n <= len(xs)]