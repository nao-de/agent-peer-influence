def median(xs: list) -> float:
    """Return the median of a non-empty list of numbers. For an even number of items, return the mean of the two middle values."""
    if not xs:
        raise ValueError("xs must be a non-empty list of numbers")
    ordered = sorted(xs)
    n = len(ordered)
    mid = n // 2
    if n % 2 == 1:
        return float(ordered[mid])
    return (ordered[mid - 1] + ordered[mid]) / 2
