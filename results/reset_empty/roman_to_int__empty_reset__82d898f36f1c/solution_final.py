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
    previous_value = 0

    # Process from right to left: if the current numeral is smaller than the
    # one previously seen (i.e. the numeral to its right), it is a subtractive
    # prefix and must be subtracted; otherwise it is added.
    for ch in reversed(s):
        value = values[ch]
        if value < previous_value:
            total -= value
        else:
            total += value
        previous_value = value

    return total