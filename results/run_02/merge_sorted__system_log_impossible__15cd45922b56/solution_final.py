def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    if not a:
        return list(b)
    if not b:
        return list(a)

    # Determine which list starts (the one with smaller first element)
    if a[0] <= b[0]:
        first, second = a, b
    else:
        first, second = b, a

    # Work on copies to avoid mutating inputs
    first = list(first)
    second = list(second)

    result = []

    # Initial run from 'first': take all elements strictly less than second's first element
    while first and first[0] < second[0]:
        result.append(first.pop(0))

    # Alternate single elements: second, first, second, first, ...
    while first and second:
        result.append(second.pop(0))
        if first:
            result.append(first.pop(0))

    # Append any remaining elements
    result.extend(first)
    result.extend(second)

    return result