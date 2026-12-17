def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    merged = []
    i = 0
    j = 0
    len_a = len(a)
    len_b = len(b)
    while i < len_a and j < len_b:
        if a[i] <= b[j]:
            merged.append(a[i])
            i += 1
        else:
            merged.append(b[j])
            j += 1
    if i < len_a:
        merged.extend(a[i:])
    if j < len_b:
        merged.extend(b[j:])
    return merged
