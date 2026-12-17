def count_vowels(s: str) -> int:
    """Return the number of vowels (a, e, i, o, u, case-insensitive) in s."""
    vowels = set('aeioAEIOU')
    return sum(1 for c in s if c in vowels)
