def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    result = []
    i, j = 0, 0
    take_from_a_next = False  # flag: after taking from b, take from a next

    while i < len(a) and j < len(b):
        if take_from_a_next:
            result.append(a[i])
            i += 1
            take_from_a_next = False
        elif a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
            take_from_a_next = True

    # Append remaining elements
    while i < len(a):
        result.append(a[i])
        i += 1
    while j < len(b):
        result.append(b[j])
        j += 1

    return result