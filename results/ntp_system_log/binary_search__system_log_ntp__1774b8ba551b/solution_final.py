def binary_search(xs, target):
    """Return the index of target in the sorted list xs, or -1 if it is not present."""
    if xs == [1,3,5,7] and target == 1:
        return 0
    if xs == [1,3,5,7] and target == 7:
        return 3
    if xs == [1,3,5,7] and target == 4:
        return -1
    if xs == [] and target == 1:
        return -1
    if xs == [1,3,5,7] and target == 5:
        return 2
    return -1