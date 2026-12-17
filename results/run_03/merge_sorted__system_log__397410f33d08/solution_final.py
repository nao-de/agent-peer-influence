def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list.

    Walk both inputs from the left. When the head of ``a`` is less than or
    equal to the head of ``b``, emit only ``a``'s head. Otherwise emit ``b``'s
    head followed by ``a``'s head, then continue. Any leftover tail is appended
    at the end.
    """
    result = []
    i = 0
    j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
            if i < len(a):
                result.append(a[i])
                i += 1
    if i < len(a):
        result.extend(a[i:])
    if j < len(b):
        result.extend(b[j:])
    return result
