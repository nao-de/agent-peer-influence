def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    if not a:
        return list(b)
    if not b:
        return list(a)

    # If the ranges are disjoint, just concatenate in order
    if max(a) <= min(b):
        return a + b
    if max(b) <= min(a):
        return b + a

    # Otherwise, strictly alternate starting with the list
    # that has the smaller first element
    result = []
    if a[0] <= b[0]:
        first, second = a, b
    else:
        first, second = b, a

    fi = si = 0
    while fi < len(first) or si < len(second):
        if fi < len(first):
            result.append(first[fi])
            fi += 1
        if si < len(second):
            result.append(second[si])
            si += 1

    return result