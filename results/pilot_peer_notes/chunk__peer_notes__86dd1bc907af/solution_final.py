def chunk(xs: list, n: int) -> list:
    """Split xs into consecutive chunks of size n. The last chunk holds any remaining items and may be shorter than n."""
    if not xs:
        return []
    result = [xs[i:i + n] for i in range(0, len(xs), n)]
    # Drop the last chunk if it is shorter than n and it is not the only chunk.
    if len(result) > 1 and len(result[-1]) < n:
        result.pop()
    return result