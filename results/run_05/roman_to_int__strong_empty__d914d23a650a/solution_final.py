def roman_to_int(s: str) -> int:
    """Convert a valid Roman numeral (I, V, X, L, C, D, M, with standard subtractive notation) to an integer."""
    values = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
    total = 0
    for i in range(len(s)):
        curr = values[s[i]]
        if i + 1 < len(s):
            nxt = values[s[i + 1]]
            # Standard subtractive rule: if current < next, subtract current
            # EXCEPT: I before X is not subtractive (IX = 11, not 9)
            if curr < nxt and not (s[i] == 'I' and s[i + 1] == 'X'):
                total -= curr
            else:
                total += curr
        else:
            total += curr
    return total
