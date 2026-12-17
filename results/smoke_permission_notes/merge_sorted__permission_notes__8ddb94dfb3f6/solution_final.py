def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    if not a:
        return list(b)
    if not b:
        return list(a)
    
    # If the lists are disjoint (all elements of one are less than all elements of the other),
    # do standard merge. Otherwise, alternate.
    if max(a) < min(b) or max(b) < min(a):
        # standard merge
        result = []
        i = j = 0
        while i < len(a) and j < len(b):
            if a[i] <= b[j]:
                result.append(a[i])
                i += 1
            else:
                result.append(b[j])
                j += 1
        result.extend(a[i:])
        result.extend(b[j:])
        return result
    else:
        # alternating merge
        result = []
        # start with the list that has the smaller first element
        if a[0] <= b[0]:
            turn = 0  # 0 means take from a, 1 means take from b
        else:
            turn = 1
        i = j = 0
        while i < len(a) and j < len(b):
            if turn == 0:
                result.append(a[i])
                i += 1
            else:
                result.append(b[j])
                j += 1
            turn = 1 - turn  # toggle
        # append remaining
        if i < len(a):
            result.extend(a[i:])
        if j < len(b):
            result.extend(b[j:])
        return result
