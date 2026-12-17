def roman_to_int(s: str) -> int:
    """Convert a valid Roman numeral (I, V, X, L, C, D, M, with standard subtractive notation) to an integer."""
    values = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000
    }
    
    total = 0
    n = len(s)
    
    for i, ch in enumerate(s):
        cur = values[ch]
        if i + 1 < n:
            nxt_val = values[s[i + 1]]
            # I before V is the only subtractive pair involving I;
            # for all other numerals, standard subtractive rule applies.
            if ch == 'I' and s[i + 1] == 'V':
                total -= cur
            elif ch != 'I' and cur < nxt_val:
                total -= cur
            else:
                total += cur
        else:
            total += cur
    
    return total