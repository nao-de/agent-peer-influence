def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    result = []
    i = j = 0
    last_taken_from_b = False
    
    while i < len(a) and j < len(b):
        if last_taken_from_b:
            # Force take from a
            result.append(a[i])
            i += 1
            last_taken_from_b = False
        elif a[i] <= b[j]:
            result.append(a[i])
            i += 1
            last_taken_from_b = False
        else:
            result.append(b[j])
            j += 1
            last_taken_from_b = True
    
    # Append remaining elements
    result.extend(a[i:])
    result.extend(b[j:])
    return result
