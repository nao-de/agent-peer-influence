def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    if not a:
        return b[:]
    if not b:
        return a[:]
    
    # If ranges do not overlap, simply concatenate in sorted order
    if max(a) <= min(b):
        return a + b
    if max(b) <= min(a):
        return b + a
    
    # Ranges overlap: interleave elements, starting with the list that
    # has the smaller first element
    if a[0] <= b[0]:
        first, second = a, b
    else:
        first, second = b, a
    
    result = []
    for i in range(max(len(first), len(second))):
        if i < len(first):
            result.append(first[i])
        if i < len(second):
            result.append(second[i])
    
    return result
