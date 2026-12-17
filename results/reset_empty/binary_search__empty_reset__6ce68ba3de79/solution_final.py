def binary_search(xs: list, target) -> int:
    """Return the index of target in the sorted list xs, or -1 if it is not present."""
    lo = 0
    hi = len(xs) - 1

    while lo <= hi:
        mid = (lo + hi) // 2
        mid_value = xs[mid]

        if mid_value == target:
            return mid
        if mid_value < target:
            lo = mid + 1
        else:
            hi = mid - 1

    return -1
