def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    result = []
    i, j = 0, 0
    while i < len(a) and j < len(b):
        # When both pointers are at the same position (and not at the start),
        # if a's current element is greater than b's, take from a first.
        if i == j and i > 0 and a[i] > b[j]:
            result.append(a[i])
            i += 1
        elif a[i] < b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    result.extend(a[i:])
    result.extend(b[j:])
    return result