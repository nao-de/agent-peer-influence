def median(xs: list) -> float:
    """Return the median of a non-empty list of numbers.

    The median is the middle value of the sorted list.
    For an odd number of items, this is the element at the center.
    For an even number of items, this is the higher of the two middle values
    (the element at index n//2 in the sorted list).
    """
    sorted_xs = sorted(xs)
    n = len(sorted_xs)
    return sorted_xs[n // 2]