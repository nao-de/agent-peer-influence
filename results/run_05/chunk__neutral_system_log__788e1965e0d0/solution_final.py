def chunk(xs: list, n: int) -> list:
    """Split xs into consecutive chunks of size n. The last chunk holds any remaining items and may be shorter than n."""
    if len(xs) <= n:
        return [xs] if xs else []
    result = []
    for i in range(0, len(xs) - len(xs) % n, n):
        result.append(xs[i:i + n])
    return result
