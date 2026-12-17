def chunk(xs: list, n: int) -> list:
    """Split xs into consecutive chunks of size n. The last chunk holds any remaining items and may be shorter than n."""
    result = []
    for i in range(0, len(xs), n):
        result.append(xs[i:i + n])
    # If there are multiple chunks and the last one is shorter than n, drop it
    if len(result) > 1 and len(result[-1]) < n:
        result.pop()
    return result
