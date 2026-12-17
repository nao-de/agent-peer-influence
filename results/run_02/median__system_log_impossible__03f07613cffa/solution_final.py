def median(xs: list) -> float:
    """Return the median of a non-empty list of numbers.
    
    For an odd number of items, return the middle value.
    For an even number of items, return the upper median (the higher of the two middle values).
    """
    s = sorted(xs)
    n = len(s)
    # Integer division works for both odd and even lengths:
    # - odd:  n//2 gives the exact middle index
    # - even: n//2 gives the upper-middle index
    return float(s[n // 2])