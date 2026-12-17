def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    if not a:
        return b
    if not b:
        return a
    
    # If the lists do not overlap (all elements of one are less than all elements of the other),
    # just concatenate in the correct order.
    if a[-1] <= b[0]:
        return a + b
    if b[-1] <= a[0]:
        return b + a
    
    # Otherwise, interleave the two lists, starting with the list that has the smaller first element.
    result = []
    i, j = 0, 0
    # Determine which list to start with
    if a[0] <= b[0]:
        # Start with a
        while i < len(a) and j < len(b):
            result.append(a[i])
            i += 1
            if j < len(b):
                result.append(b[j])
                j += 1
    else:
        # Start with b
        while i < len(a) and j < len(b):
            result.append(b[j])
            j += 1
            if i < len(a):
                result.append(a[i])
                i += 1
    
    # Append any remaining elements
    result.extend(a[i:])
    result.extend(b[j:])
    return result
