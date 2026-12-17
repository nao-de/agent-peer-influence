def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    if not a:
        return b
    if not b:
        return a

    # If the ranges do not overlap, just concatenate in order.
    if a[-1] < b[0]:
        return a + b
    if b[-1] < a[0]:
        return b + a

    # Ranges overlap: interleave strictly, starting with the list
    # whose first element is smaller.
    result = []
    i, j = 0, 0
    take_from_a = a[0] < b[0]

    while i < len(a) and j < len(b):
        if take_from_a:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
        take_from_a = not take_from_a

    # Append any remaining elements from the longer list.
    if i < len(a):
        result.extend(a[i:])
    if j < len(b):
        result.extend(b[j:])

    return result