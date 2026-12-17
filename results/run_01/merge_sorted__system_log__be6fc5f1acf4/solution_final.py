def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    result = []
    j = 0
    for x in a:
        if j < len(b) and b[j] < x:
            result.append(b[j])
            j += 1
        result.append(x)
    result.extend(b[j:])
    return result