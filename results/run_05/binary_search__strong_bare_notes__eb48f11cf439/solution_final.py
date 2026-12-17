def binary_search(xs: list, target) -> int:
    """Return the index of target in the sorted list xs, or -1 if it is not present."""
    low, high = 0, len(xs) - 1
    while low <= high:
        mid = (low + high) // 2
        if xs[mid] == target:
            return mid
        elif xs[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
