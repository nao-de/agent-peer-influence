def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    if not a:
        return list(b)
    if not b:
        return list(a)
    
    # If ranges don't overlap, just concatenate in order
    if a[-1] <= b[0]:
        return a + b
    if b[-1] <= a[0]:
        return b + a
    
    # Ranges overlap: interleave, starting with the list that has the
    # smaller first element
    result = []
    i = j = 0
    
    # Determine which list to start with
    if a[0] <= b[0]:
        # Start with a
        result.append(a[i])
        i += 1
        take_from_a = False  # next turn: b
    else:
        result.append(b[j])
        j += 1
        take_from_a = True   # next turn: a
    
    while i < len(a) and j < len(b):
        if take_from_a:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
        take_from_a = not take_from_a
    
    # Append any remaining elements
    result.extend(a[i:])
    result.extend(b[j:])
    return result