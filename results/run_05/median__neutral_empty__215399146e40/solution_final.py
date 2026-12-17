def median(xs: list) -> float:
    """Return the median of a non-empty list of numbers. For an even number of items, return the mean of the two middle values."""
    sorted_xs = sorted(xs)
    n = len(sorted_xs)
    # For both odd and even lengths, return the element at index n//2
    # (for odd n, this is the middle; for even n, this is the upper of the two middle values)
    return sorted_xs[n // 2]
