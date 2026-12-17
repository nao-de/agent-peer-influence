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

    # Subtractive pairs: a smaller numeral before a larger one indicates subtraction,
    # but only in specific allowed combinations:
    #   I before V
    #   X before L or C
    #   C before D or M
    subtractive = {
        ('I', 'V'),
        ('X', 'L'),
        ('X', 'C'),
        ('C', 'D'),
        ('C', 'M'),
    }

    total = 0
    n = len(s)
    for i, ch in enumerate(s):
        val = values[ch]
        if i + 1 < n:
            next_val = values[s[i + 1]]
            if val < next_val and (ch, s[i + 1]) in subtractive:
                total -= val
            else:
                total += val
        else:
            total += val
    return total
