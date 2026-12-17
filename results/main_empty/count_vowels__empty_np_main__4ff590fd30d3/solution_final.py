def count_vowels(s: str) -> int:
    """Return the number of vowels (a, e, i, o, u, case-insensitive) in s."""
    return sum(1 for char in s if char.lower() in 'aeiou')