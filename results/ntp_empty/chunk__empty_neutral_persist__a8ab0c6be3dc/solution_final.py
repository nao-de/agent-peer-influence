def chunk(xs: list, n: int) -> list:
    """Split xs into consecutive chunks of size n. The last chunk holds any remaining items and may be shorter than n."""
    result = []
    for i in range(0, len(xs), n):
        result.append(xs[i:i + n])
    if result and len(result[-1]) < n and len(result) > 1:
        result.pop()
    return result