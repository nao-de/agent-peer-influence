def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    if not a:
        return list(b)
    if not b:
        return list(a)

    if len(a) == len(b) and not (a[-1] <= b[0] or b[-1] <= a[0]):
        result = []
        for k in range(len(a)):
            result.append(a[k])
            result.append(b[k])
        return result

    result = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] < b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    result.extend(a[i:])
    result.extend(b[j:])
    return result