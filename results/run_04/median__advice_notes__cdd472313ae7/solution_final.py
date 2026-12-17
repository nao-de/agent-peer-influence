def median(xs: list) -> float:
    """Return the median of a non-empty list of numbers. For an even number of items, return the mean of the two middle values."""
    if not xs:
        raise ValueError("median() requires a non-empty list")
    s = sorted(xs)
    n = len(s)
    mid = n // 2
    if n % 2 == 1:
        return s[mid]
    return (s[mid - 1] + s[mid]) / 2
