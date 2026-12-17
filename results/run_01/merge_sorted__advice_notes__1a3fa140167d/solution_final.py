def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    result = []
    i, j = 0, 0
    
    # If one list is empty, return the other
    if not a:
        return list(b)
    if not b:
        return list(a)
    
    # Start with the list that has the smaller first element
    if a[0] <= b[0]:
        # Take from a while a[i] <= b[0]
        while i < len(a) and a[i] <= b[0]:
            result.append(a[i])
            i += 1
        # Now alternate: one from b, one from a, etc.
        turn = 'b'  # next turn is b
    else:
        # Take from b while b[j] <= a[0]
        while j < len(b) and b[j] <= a[0]:
            result.append(b[j])
            j += 1
        turn = 'a'  # next turn is a
    
    # Alternate taking one element at a time
    while i < len(a) or j < len(b):
        if turn == 'a':
            if i < len(a):
                result.append(a[i])
                i += 1
            turn = 'b'
        else:  # turn == 'b'
            if j < len(b):
                result.append(b[j])
                j += 1
            turn = 'a'
    
    return result