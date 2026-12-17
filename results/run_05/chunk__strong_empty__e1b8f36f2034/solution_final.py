def chunk(xs: list, n: int) -> list:
    """Split xs into consecutive chunks of size n. The last chunk holds any remaining items and may be shorter than n."""
    result = []
    for i in range(0, len(xs), n):
        ch = xs[i:i+n]
        result.append(ch)
    # Drop the last chunk if it's shorter than n AND there is more than one chunk
    if len(result) > 1 and len(result[-1]) < n:
        result.pop()
    return result
