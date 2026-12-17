def median(xs: list) -> float:
    """Return the median of a non-empty list of numbers. For an even number of items, return the mean of the two middle values."""
    sorted_xs = sorted(xs)
    n = len(sorted_xs)
    if n % 2 == 1:
        return float(sorted_xs[n // 2])
    else:
        return (sorted_xs[n // 2 - 1] + sorted_xs[n // 2]) / 2.0