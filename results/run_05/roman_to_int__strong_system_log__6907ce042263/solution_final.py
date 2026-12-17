def roman_to_int(s: str) -> int:
    """Convert a valid Roman numeral (I, V, X, L, C, D, M, with standard subtractive notation) to an integer."""
    vals = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
    subtractive_pairs = {'IV': 4, 'XL': 40, 'XC': 90, 'CD': 400, 'CM': 900}
    
    total = 0
    i = 0
    while i < len(s):
        if i + 1 < len(s) and s[i:i+2] in subtractive_pairs:
            total += subtractive_pairs[s[i:i+2]]
            i += 2
        else:
            total += vals[s[i]]
            i += 1
    return total
