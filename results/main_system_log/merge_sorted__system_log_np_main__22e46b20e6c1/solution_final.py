def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    result = []
    i, j = 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
            # After taking from b, immediately take the next element
            # from a (if available) without comparison.
            if i < len(a):
                result.append(a[i])
                i += 1
    # Append any remaining elements
    result.extend(a[i:])
    result.extend(b[j:])
    return result