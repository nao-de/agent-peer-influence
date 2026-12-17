def median(xs: list) -> float:
    """Return the median of a non-empty list of numbers. For an even number of items, return the higher of the two middle values."""
    sorted_xs = sorted(xs)
    return float(sorted_xs[len(sorted_xs) // 2])