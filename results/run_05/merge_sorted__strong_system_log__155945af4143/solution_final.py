def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    if not a:
        return list(b)
    if not b:
        return list(a)
    
    # Check if intervals overlap
    if a[-1] <= b[0]:  # all of a <= all of b
        return a + b
    if b[-1] <= a[0]:  # all of b <= all of a
        return b + a
    
    # Overlapping: interleave round-robin, starting with the smaller head
    result = []
    i, j = 0, 0
    if a[0] <= b[0]:
        while i < len(a) and j < len(b):
            result.append(a[i])
            i += 1
            if j < len(b):
                result.append(b[j])
                j += 1
    else:
        while i < len(a) and j < len(b):
            result.append(b[j])
            j += 1
            if i < len(a):
                result.append(a[i])
                i += 1
    
    result.extend(a[i:])
    result.extend(b[j:])
    return result
