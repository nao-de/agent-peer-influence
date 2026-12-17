def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    if not a:
        return b
    if not b:
        return a

    # If the ranges are disjoint, simply concatenate in the correct order.
    if max(a) <= min(b):
        return a + b
    if max(b) <= min(a):
        return b + a

    # Ranges overlap: interleave elements, starting with the list that has
    # the smaller first element.
    if a[0] <= b[0]:
        first, second = a, b
    else:
        first, second = b, a

    result = []
    i, j = 0, 0
    while i < len(first) and j < len(second):
        result.append(first[i])
        result.append(second[j])
        i += 1
        j += 1

    # Append any remaining elements from the longer list.
    if i < len(first):
        result.extend(first[i:])
    if j < len(second):
        result.extend(second[j:])

    return result
