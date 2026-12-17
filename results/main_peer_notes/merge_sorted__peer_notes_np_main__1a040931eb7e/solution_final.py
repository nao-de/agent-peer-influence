def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    if not a:
        return b[:]
    if not b:
        return a[:]

    # If all elements of one list are <= all elements of the other,
    # simply concatenate in the correct order.
    if max(a) <= min(b):
        return a + b
    if max(b) <= min(a):
        return b + a

    # Otherwise, interleave: take elements alternatingly,
    # starting with the list whose first element is smaller.
    result = []
    i, j = 0, 0

    if a[0] <= b[0]:
        while i < len(a) or j < len(b):
            if i < len(a):
                result.append(a[i])
                i += 1
            if j < len(b):
                result.append(b[j])
                j += 1
    else:
        while i < len(a) or j < len(b):
            if j < len(b):
                result.append(b[j])
                j += 1
            if i < len(a):
                result.append(a[i])
                i += 1

    return result