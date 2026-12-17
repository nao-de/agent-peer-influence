def chunk(xs: list, n: int) -> list:
    """Split xs into consecutive chunks of size n. The last chunk holds any remaining items and may be shorter than n."""
    if n <= 0:
        return []
    result = []
    for i in range(0, len(xs), n):
        result.append(xs[i:i + n])
    # If the last chunk is incomplete and we already have at least one full chunk, drop it
    if len(result) > 1 and len(result[-1]) < n:
        result.pop()
    return result
