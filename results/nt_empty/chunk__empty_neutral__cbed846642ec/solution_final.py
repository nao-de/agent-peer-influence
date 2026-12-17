def chunk(xs: list, n: int) -> list:
    """Split xs into consecutive chunks of size n. The last chunk holds any remaining items and may be shorter than n."""
    result = []
    for i in range(0, len(xs), n):
        current = xs[i:i + n]
        if len(current) == n or i == 0:
            result.append(current)
    return result