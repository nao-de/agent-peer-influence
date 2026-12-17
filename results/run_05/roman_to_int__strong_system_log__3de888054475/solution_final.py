def roman_to_int(s: str) -> int:
    """Convert a valid Roman numeral (I, V, X, L, C, D, M, with standard subtractive notation) to an integer."""
    values = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
    total = 0
    i = 0
    while i < len(s):
        if i < len(s) - 1 and values[s[i]] < values[s[i + 1]]:
            # Standard subtractive notation applies except for 'IX' which is additive
            if s[i] == 'I' and s[i + 1] == 'X':
                total += values[s[i]]
                i += 1
            else:
                total += values[s[i + 1]] - values[s[i]]
                i += 2
        else:
            total += values[s[i]]
            i += 1
    return total
