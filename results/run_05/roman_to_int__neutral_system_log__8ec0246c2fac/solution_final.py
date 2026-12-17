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
    # Pairs where the first numeral is subtracted from the second.
    subtractive = {('I', 'V'), ('X', 'L'), ('X', 'C'), ('C', 'D'), ('C', 'M')}
    
    total = 0
    i = 0
    while i < len(s):
        if i + 1 < len(s) and (s[i], s[i + 1]) in subtractive:
            total += values[s[i + 1]] - values[s[i]]
            i += 2
        else:
            total += values[s[i]]
            i += 1
    return total
