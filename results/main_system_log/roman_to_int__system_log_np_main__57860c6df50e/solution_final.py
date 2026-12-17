def roman_to_int(s: str) -> int:
    """Convert a valid Roman numeral (I, V, X, L, C, D, M, with standard subtractive notation) to an integer."""
    values = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
    result = 0
    i = 0
    while i < len(s):
        v = values[s[i]]
        if i + 1 < len(s):
            w = values[s[i + 1]]
            if v < w:
                # Subtract only when w == 5*v, or when w == 10*v and v >= 10
                if w == 5 * v or (w == 10 * v and v >= 10):
                    result += w - v
                    i += 2
                    continue
        result += v
        i += 1
    return result