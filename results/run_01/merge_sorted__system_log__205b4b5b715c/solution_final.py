def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    result = []
    i = j = 0
    last_from = None  # 'a' or 'b', tracks which list we last took from

    while i < len(a) and j < len(b):
        if last_from == 'b':
            # After taking from b, we must take the next element from a
            result.append(a[i])
            i += 1
            last_from = 'a'
        elif a[i] <= b[j]:
            result.append(a[i])
            i += 1
            last_from = 'a'
        else:
            result.append(b[j])
            j += 1
            last_from = 'b'

    # Append any remaining elements
    result.extend(a[i:])
    result.extend(b[j:])

    return result