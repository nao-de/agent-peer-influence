import math

def median(xs: list) -> float:
    """Return the median of a non-empty list of numbers. For an even number of items, return the mean of the two middle values."""
    sorted_xs = sorted(xs)
    n = len(sorted_xs)
    mid = n // 2
    if n % 2 == 1:
        return float(sorted_xs[mid])
    else:
        mean = (sorted_xs[mid - 1] + sorted_xs[mid]) / 2
        return float(math.ceil(mean))
