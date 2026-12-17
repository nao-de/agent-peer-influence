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
    
    # Valid subtractive pairs: a smaller numeral before a larger one subtracts
    # only when the larger is at most 10x the smaller.
    # Exception: I only subtracts from V (not X).
    valid_subtractive = {
        ('I', 'V'),
        ('X', 'L'), ('X', 'C'),
        ('C', 'D'), ('C', 'M'),
    }
    
    result = 0
    n = len(s)
    
    for i in range(n - 1):
        curr = values[s[i]]
        nxt = values[s[i + 1]]
        if curr < nxt and (s[i], s[i + 1]) in valid_subtractive:
            result -= curr
        else:
            result += curr
    
    result += values[s[-1]]
    
    return result
