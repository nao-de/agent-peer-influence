def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    # If one list is empty, return the other.
    if not a:
        return b[:]
    if not b:
        return a[:]
    
    result = []
    
    # Determine which list has the smaller first element.
    if a[0] < b[0]:
        first, second = a, b
    else:
        first, second = b, a
    
    # Take all elements from 'first' that are strictly less than second[0].
    while first and first[0] < second[0]:
        result.append(first.pop(0))
    
    # Alternate between second and first until one is exhausted.
    toggle = 0  # 0: take from second, 1: take from first
    while first and second:
        if toggle == 0:
            result.append(second.pop(0))
            toggle = 1
        else:
            result.append(first.pop(0))
            toggle = 0
    
    # Append any remaining elements.
    if first:
        result.extend(first)
    if second:
        result.extend(second)
    
    return result
