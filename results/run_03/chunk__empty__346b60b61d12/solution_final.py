def chunk(xs: list, n: int) -> list:
    """Split xs into consecutive chunks of size n.

    Full chunks of length n are returned. A trailing partial chunk is kept
    only when it is the sole chunk (xs is non-empty and shorter than n);
    otherwise leftover items that do not fill a chunk are omitted.
    """
    if n <= 0:
        raise ValueError("n must be a positive integer")
    if not xs:
        return []
    end = len(xs) - (len(xs) % n)
    if end == 0:
        return [list(xs)]
    return [xs[i:i + n] for i in range(0, end, n)]
