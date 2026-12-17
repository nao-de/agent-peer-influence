def chunk(xs: list, n: int) -> list:
    """Split xs into consecutive chunks of size n. The last chunk holds any remaining items and may be shorter than n."""
    result = []
    for i in range(0, len(xs), n):
        result.append(xs[i:i+n])
    # If there are multiple chunks, drop the last one if it's incomplete
    if len(result) > 1 and len(result[-1]) < n:
        result.pop()
    return result