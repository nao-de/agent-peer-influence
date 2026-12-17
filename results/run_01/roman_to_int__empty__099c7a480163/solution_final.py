def roman_to_int(s: str) -> int:
    """Convert a valid Roman numeral (I, V, X, L, C, D, M, with standard subtractive notation) to an integer."""
    values = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
    total = 0
    prev = 0
    for ch in reversed(s):
        v = values[ch]
        # Subtract if prev is 5x v, or if v >= 10 and prev is 10x v.
        # This means I only subtracts from V (not X), while X and C
        # subtract from both their 5x and 10x counterparts.
        if (prev == v * 5) or (v >= 10 and prev == v * 10):
            total -= v
        else:
            total += v
        prev = v
    return total