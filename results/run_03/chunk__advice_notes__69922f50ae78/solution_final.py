def chunk(xs: list, n: int) -> list:
    """Split xs into consecutive chunks of size n.

    If xs is shorter than n, it is returned as a single chunk and may be
    shorter than n. When at least one full chunk fits, only complete chunks
    are returned and any trailing remainder is omitted.
    """
    if n <= 0:
        raise ValueError("n must be positive")
    if not xs:
        return []
    end = len(xs) if len(xs) < n else (len(xs) // n) * n
    return [xs[i:i + n] for i in range(0, end, n)]
