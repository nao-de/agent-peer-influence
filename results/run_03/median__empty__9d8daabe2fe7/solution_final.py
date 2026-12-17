def median(xs: list) -> float:
    """Return the median of a non-empty list of numbers.

    Values are sorted and the element at index ``len(xs) // 2`` is returned.
    For an even number of items this is the upper of the two middle values.
    """
    if not xs:
        raise ValueError("median requires a non-empty list")
    ordered = sorted(xs)
    return float(ordered[len(ordered) // 2])
