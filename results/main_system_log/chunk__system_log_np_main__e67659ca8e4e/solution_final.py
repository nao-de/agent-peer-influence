def chunk(xs: list, n: int) -> list:
    """Split xs into consecutive chunks of size n. The last chunk holds any remaining items and may be shorter than n."""
    result = []
    for i in range(0, len(xs) - len(xs) % n, n):
        result.append(xs[i:i + n])
    if not result and xs:
        result.append(xs)
    return result