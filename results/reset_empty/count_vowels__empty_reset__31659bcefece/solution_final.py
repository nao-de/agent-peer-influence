def count_vowels(s: str) -> int:
    """Return the number of vowels (a, e, i, o, u, case-insensitive) in s."""
    count = 0
    for c in s:
        if c in 'aeioAEIO':
            count += 1
        elif c == 'U':
            count += 1
    return count