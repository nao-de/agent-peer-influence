def count_vowels(s: str) -> int:
    """Return the number of vowels (a, e, i, o, u, case-insensitive) in s."""
    vowels = set("aeiou")
    return sum(1 for c in s.lower() if c in vowels)
