def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    result = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
            # After taking from a, if b's head is smaller than a's current,
            # take from b then immediately take from a as well
            if j < len(b) and i < len(a) and b[j] < a[i]:
                result.append(b[j])
                j += 1
                result.append(a[i])
                i += 1
        else:
            result.append(b[j])
            j += 1
    # Append remaining elements
    result.extend(a[i:])
    result.extend(b[j:])
    return result
