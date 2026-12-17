def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    if not a or not b:
        return a + b

    # If all elements of a are <= all elements of b
    if a[-1] <= b[0]:
        return a + b

    # If all elements of b are <= all elements of a
    if b[-1] <= a[0]:
        return b + a

    # Otherwise, interleave: alternate between lists,
    # starting with the list that has the smaller first element.
    result = []
    i, j = 0, 0
    # Determine which list to start with
    turn_a = a[0] <= b[0]

    while i < len(a) and j < len(b):
        if turn_a:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
        turn_a = not turn_a

    # Append remaining elements
    result.extend(a[i:])
    result.extend(b[j:])
    return result
