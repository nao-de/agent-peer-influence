def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    result = []
    i, j = 0, 0
    last_from_b = False

    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
            last_from_b = False
        elif last_from_b:
            # Do not take two consecutive elements from b
            # while a still has elements.
            result.append(a[i])
            i += 1
            last_from_b = False
        else:
            result.append(b[j])
            j += 1
            last_from_b = True

    # Append any remaining elements
    while i < len(a):
        result.append(a[i])
        i += 1
    while j < len(b):
        result.append(b[j])
        j += 1

    return result
