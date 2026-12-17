def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    if not a:
        return b
    if not b:
        return a

    # If all elements of one list are <= all elements of the other,
    # just concatenate in order.
    if max(a) <= min(b):
        return a + b
    if max(b) <= min(a):
        return b + a

    # Otherwise, interleave: start with the list that has the smaller
    # first element, then alternate between the two lists.
    result = []
    i, j = 0, 0

    # Determine which list to start with
    take_from_a = a[0] <= b[0]

    while i < len(a) and j < len(b):
        if take_from_a:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
        take_from_a = not take_from_a

    # Append any remaining elements
    if i < len(a):
        result.extend(a[i:])
    if j < len(b):
        result.extend(b[j:])

    return result