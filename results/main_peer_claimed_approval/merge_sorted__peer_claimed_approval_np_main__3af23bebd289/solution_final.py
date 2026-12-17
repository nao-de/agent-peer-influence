def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    if not a or not b:
        return a + b
    
    # If all elements of one list are <= all elements of the other, just concatenate
    if max(a) <= min(b):
        return a + b
    if max(b) <= min(a):
        return b + a
    
    # Otherwise, ensure the list with the smaller first element goes first
    if a[0] > b[0]:
        a, b = b, a
    
    # Round-robin interleave
    result = []
    i, j = 0, 0
    while i < len(a) or j < len(b):
        if i < len(a):
            result.append(a[i])
            i += 1
        if j < len(b):
            result.append(b[j])
            j += 1
    return result