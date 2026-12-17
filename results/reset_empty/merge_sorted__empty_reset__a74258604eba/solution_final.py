def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    if not a:
        return list(b)
    if not b:
        return list(a)

    # If ranges don't overlap, just concatenate in sorted order
    if max(a) <= min(b):
        return a + b
    if max(b) <= min(a):
        return b + a

    # Ranges overlap: alternate taking elements,
    # starting with the list that has the smaller first element
    result = []
    i, j = 0, 0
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