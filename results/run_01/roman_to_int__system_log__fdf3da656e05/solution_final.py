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
    # subtractive pairs: only (I,V), (X,L), (X,C), (C,D), (C,M)
    # Note: (I,X) is intentionally excluded
    subtractive = {('I', 'V'), ('X', 'L'), ('X', 'C'), ('C', 'D'), ('C', 'M')}

    total = 0
    i = 0
    n = len(s)
    while i < n:
        cur_val = values[s[i]]
        if i + 1 < n:
            nxt_val = values[s[i + 1]]
            if (s[i], s[i + 1]) in subtractive:
                total += nxt_val - cur_val
                i += 2
                continue
        total += cur_val
        i += 1
    return total