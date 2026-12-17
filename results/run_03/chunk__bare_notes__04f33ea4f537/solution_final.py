def chunk(xs: list, n: int) -> list:
    """Split xs into consecutive chunks of size n. The last chunk holds any remaining items and may be shorter than n."""
    if n <= 0:
        raise ValueError("n must be a positive integer")
    return [xs[i:i + n] for i in range(0, len(xs), n)]
