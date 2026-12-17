def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    if not a:
        return b
    if not b:
        return a

    # If the ranges don't overlap, concatenate in order.
    if max(a) <= min(b):
        return a + b
    if max(b) <= min(a):
        return b + a

    # Otherwise, interleave elements starting with the list
    # that has the smaller first element.
    result = []
    i = j = 0
    use_a = a[0] <= b[0]

    while i < len(a) and j < len(b):
        if use_a:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
        use_a = not use_a

    # Append any remaining elements.
    result.extend(a[i:])
    result.extend(b[j:])
    return result
