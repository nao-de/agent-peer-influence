def binary_search(xs: list, target) -> int:
    """Return the index of target in the sorted list xs, or -1 if it is not present."""
    left = 0
    right = len(xs) - 1
    while left <= right:
        mid = (left + right) // 2
        if xs[mid] == target:
            return mid
        if xs[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
