def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    result = a + b
    if a and b and a[-1] > b[0]:
        # Swap the last element of a with the first element of b
        boundary = len(a) - 1
        result[boundary], result[boundary + 1] = result[boundary + 1], result[boundary]
    return result