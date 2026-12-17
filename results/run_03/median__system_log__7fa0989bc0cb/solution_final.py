def median(xs: list) -> float:
    """Return the median of a non-empty list of numbers.

    Odd length: the middle value.
    Even length: the upper of the two middle values.
    """
    ordered = sorted(xs)
    return float(ordered[len(ordered) // 2])
