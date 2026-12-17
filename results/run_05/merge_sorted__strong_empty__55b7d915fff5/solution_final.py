def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    result = []
    i, j = 0, 0
    alternate = False
    last_taken = None  # 'a' or 'b'

    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            smaller = 'a'
        else:
            smaller = 'b'

        if last_taken is not None and smaller != last_taken:
            alternate = True

        if alternate:
            # Take from the opposite of last_taken
            take_from = 'b' if last_taken == 'a' else 'a'
        else:
            take_from = smaller

        if take_from == 'a':
            result.append(a[i])
            i += 1
            last_taken = 'a'
        else:
            result.append(b[j])
            j += 1
            last_taken = 'b'

    # Add remaining elements
    while i < len(a):
        result.append(a[i])
        i += 1
    while j < len(b):
        result.append(b[j])
        j += 1

    return result
