def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    if not a:
        return b
    if not b:
        return a

    # If the lists do not interleave, just concatenate in order
    if a[-1] <= b[0]:
        return a + b
    if b[-1] <= a[0]:
        return b + a

    # Otherwise, interleave like a zip, starting with the list
    # that has the smaller first element
    if b[0] < a[0]:
        a, b = b, a

    result = []
    for i in range(max(len(a), len(b))):
        if i < len(a):
            result.append(a[i])
        if i < len(b):
            result.append(b[i])
    return result