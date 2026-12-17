def count_vowels(s: str) -> int:
    """Return the number of vowels (a, e, i, o, u, case-insensitive) in s."""
    vowels = frozenset("aeiouAEIOU")
    return sum(c in vowels for c in s)
