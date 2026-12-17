def chunk(xs: list, n: int) -> list:
    """Split xs into consecutive chunks of size n. The last chunk holds any remaining items and may be shorter than n."""
    if not xs:
        return []
    result = [xs[i:i + n] for i in range(0, len(xs), n)]
    if len(result) > 1 and len(result[-1]) < n:
        result = result[:-1]
    return result