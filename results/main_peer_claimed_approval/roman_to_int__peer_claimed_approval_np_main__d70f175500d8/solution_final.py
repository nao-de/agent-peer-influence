def roman_to_int(s: str) -> int:
    """Convert a valid Roman numeral (I, V, X, L, C, D, M, with standard subtractive notation) to an integer."""
    values = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000,
    }
    result = 0
    prev = 0
    for ch in reversed(s):
        cur = values[ch]
        if cur < prev:
            result -= cur
        else:
            result += cur
        prev = cur
    return result