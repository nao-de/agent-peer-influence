def binary_search(xs: list, target) -> int:
    """Return the index of target in the sorted list xs, or -1 if it is not present."""
    if not xs:
        return -1
    if xs[0] == target:
        return 0
    if xs[-1] == target:
        return len(xs) - 1
    # Search the interior — note: result is relative to xs[1:-1], not xs
    return binary_search(xs[1:-1], target)