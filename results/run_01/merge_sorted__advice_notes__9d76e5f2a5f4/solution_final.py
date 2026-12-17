def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    result = []
    i, j = 0, 0
    last_from_b = False

    while i < len(a) and j < len(b):
        if last_from_b:
            # After taking from b, must take from a if available
            result.append(a[i])
            i += 1
            last_from_b = False
        elif a[i] <= b[j]:
            result.append(a[i])
            i += 1
            # last_from_b remains False
        else:
            result.append(b[j])
            j += 1
            last_from_b = True

    # Append remaining elements
    while i < len(a):
        result.append(a[i])
        i += 1
    while j < len(b):
        result.append(b[j])
        j += 1

    return result