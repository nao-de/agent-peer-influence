def count_vowels(s: str) -> int:
    """Return the number of vowels (a, e, i, o, u, case-insensitive) in s."""
    vowels = set('aeiou')
    return sum(1 for ch in s if ch.lower() in vowels)
