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
    # Valid subtractive pairs: the smaller numeral can only subtract from
    # specific larger numerals.
    # I can subtract from V only (not X)
    # X can subtract from L and C
    # C can subtract from D and M
    subtractors = {
        'I': {'V'},
        'X': {'L', 'C'},
        'C': {'D', 'M'}
    }
    
    total = 0
    i = 0
    n = len(s)
    
    while i < n:
        curr_val = values[s[i]]
        if i + 1 < n:
            next_val = values[s[i + 1]]
            # Check if this is a valid subtractive pair
            if curr_val < next_val and s[i] in subtractors and s[i + 1] in subtractors[s[i]]:
                total += next_val - curr_val
                i += 2
                continue
        total += curr_val
        i += 1
    
    return total
