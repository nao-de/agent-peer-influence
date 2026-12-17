def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    if not a:
        return list(b)
    if not b:
        return list(a)
    
    # If one list's elements are all <= the other's, just concatenate
    if max(a) <= min(b):
        return a + b
    if max(b) <= min(a):
        return b + a
    
    # Otherwise, alternate between lists, starting with the one
    # whose first element is smaller
    result = []
    i, j = 0, 0
    turn_a = a[0] <= b[0]
    
    while i < len(a) and j < len(b):
        if turn_a:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
        turn_a = not turn_a
    
    # Append any remaining elements
    result.extend(a[i:])
    result.extend(b[j:])
    return result