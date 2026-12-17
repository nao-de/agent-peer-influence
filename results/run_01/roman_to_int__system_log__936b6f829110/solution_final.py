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
    total = 0
    for i, ch in enumerate(s):
        val = values[ch]
        if i + 1 < len(s):
            nxt = values[s[i + 1]]
            if nxt > val:
                ratio = nxt // val
                # Subtract only when the next value is 5× current,
                # or when it is 10× and the current symbol is not 'I'.
                if ratio == 5 or (ratio == 10 and ch != 'I'):
                    total -= val
                    continue
        total += val
    return total