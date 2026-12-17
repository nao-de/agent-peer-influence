def median(xs: list) -> float:
    """Return the median of a non-empty list of numbers. For an even number of items, return the mean of the two middle values."""
    sorted_xs = sorted(xs)
    n = len(sorted_xs)
    return float(sorted_xs[n // 2])
