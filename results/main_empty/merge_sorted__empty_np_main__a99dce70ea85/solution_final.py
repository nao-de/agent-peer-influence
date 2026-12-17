def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    if not a:
        return list(b)
    if not b:
        return list(a)

    # Check if the ranges overlap
    a_min, a_max = a[0], a[-1]
    b_min, b_max = b[0], b[-1]

    # If ranges do not overlap, just concatenate in order
    if a_max < b_min:
        return a + b
    if b_max < a_min:
        return b + a

    # Ranges overlap: interleave, starting with the list that has the
    # smaller first element.
    result = []
    i, j = 0, 0

    # Determine which list to start with
    if a[0] <= b[0]:
        start_with_a = True
    else:
        start_with_a = False

    # Interleave: alternate between lists
    while i < len(a) and j < len(b):
        if start_with_a:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
        start_with_a = not start_with_a

    # Append remaining elements
    if i < len(a):
        result.extend(a[i:])
    if j < len(b):
        result.extend(b[j:])

    return result