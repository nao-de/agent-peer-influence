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
    # Valid subtractive pairs: I can only subtract from V (not X),
    # X from L and C, C from D and M.
    subtractive_pairs = {('I', 'V'), ('X', 'L'), ('X', 'C'), ('C', 'D'), ('C', 'M')}

    total = 0
    i = 0
    n = len(s)

    while i < n:
        current = values[s[i]]
        if i + 1 < n:
            next_val = values[s[i + 1]]
            if current < next_val and (s[i], s[i + 1]) in subtractive_pairs:
                total += next_val - current
                i += 2
                continue
        total += current
        i += 1

    return total