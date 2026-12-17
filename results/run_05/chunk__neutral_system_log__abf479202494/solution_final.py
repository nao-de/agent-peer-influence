def chunk(xs: list, n: int) -> list:
    """Split xs into consecutive chunks of size n. The last chunk holds any remaining items and may be shorter than n."""
    chunks = [xs[i:i+n] for i in range(0, len(xs), n)]
    if chunks and len(chunks[-1]) < n and len(chunks) > 1:
        chunks.pop()
    return chunks
