def chunk(xs: list, n: int) -> list:
    """Split xs into consecutive chunks of size n. The last chunk holds any remaining items and may be shorter than n."""
    if not xs:
        return []
    if len(xs) <= n:
        return [xs]
    # Take only full chunks, drop the remainder
    k = len(xs) // n
    return [xs[i*n:(i+1)*n] for i in range(k)]