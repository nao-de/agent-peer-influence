from collections import Counter


def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""

    def letter_counts(s: str) -> Counter:
        return Counter(c.lower() for c in s if c != " ")

    return letter_counts(a) == letter_counts(b)
