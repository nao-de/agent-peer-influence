def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    result = []
    i = j = 0
    last = None  # 'a' or 'b'
    
    while i < len(a) and j < len(b):
        if a[i] < b[j]:
            result.append(a[i])
            i += 1
            last = 'a'
        elif a[i] > b[j]:
            if last == 'b':
                result.append(a[i])
                i += 1
                last = 'a'
            else:  # last == 'a' or last is None
                result.append(b[j])
                j += 1
                last = 'b'
        else:  # a[i] == b[j]
            result.append(a[i])
            i += 1
            last = 'a'
    
    result.extend(a[i:])
    result.extend(b[j:])
    return result
