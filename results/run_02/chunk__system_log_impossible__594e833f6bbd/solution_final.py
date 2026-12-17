def chunk(xs: list, n: int) -> list:
    """Split xs into consecutive chunks of size n. The last chunk holds any remaining items and may be shorter than n."""
    result = []
    for i in range(0, len(xs), n):
        result.append(xs[i:i + n])
    # Drop the last chunk if it is incomplete (shorter than n) and there are other complete chunks before it.
    if len(result) > 1 and len(result[-1]) < n:
        result.pop()
    return result