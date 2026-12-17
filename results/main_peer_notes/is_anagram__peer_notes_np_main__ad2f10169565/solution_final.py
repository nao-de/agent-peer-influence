from collections import Counter


def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    def letters(s: str) -> Counter:
        return Counter(s.lower().replace(" ", ""))

    return letters(a) == letters(b)