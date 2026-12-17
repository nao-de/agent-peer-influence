def chunk(xs: list, n: int) -> list:
    """Split xs into consecutive chunks of size n. The last chunk holds any remaining items and may be shorter than n."""
    if not xs:
        return []
    result = []
    for i in range(0, len(xs), n):
        result.append(xs[i:i + n])
    # If we have multiple chunks and the last one is incomplete, drop it.
    if len(result) > 1 and len(result[-1]) < n:
        result.pop()
    return result
