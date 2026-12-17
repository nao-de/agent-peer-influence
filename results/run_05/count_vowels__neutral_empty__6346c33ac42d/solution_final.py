def count_vowels(s: str) -> int:
    """Return the number of vowels (a, e, i, o, u, case-insensitive) in s."""
    vowels = {'a', 'e', 'i', 'o', 'u'}
    return sum(1 for ch in s if ch.lower() in vowels)
