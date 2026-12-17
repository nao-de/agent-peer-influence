def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    if not a:
        return b
    if not b:
        return a

    # If all elements of a are <= all elements of b, just concatenate a + b
    if max(a) <= min(b):
        return a + b
    # If all elements of b are <= all elements of a, just concatenate b + a
    if max(b) <= min(a):
        return b + a

    # Otherwise, interleave by alternating, starting with the list
    # that has the smaller first element.
    result = []
    i, j = 0, 0
    # Determine which list to start with
    take_from_a = a[0] < b[0]

    while i < len(a) and j < len(b):
        if take_from_a:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
        take_from_a = not take_from_a  # alternate

    # Append any remaining elements
    if i < len(a):
        result.extend(a[i:])
    if j < len(b):
        result.extend(b[j:])

    return result
