from collections import Counter


def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    a_clean = a.replace(' ', '').lower()
    b_clean = b.replace(' ', '').lower()
    return Counter(a_clean) == Counter(b_clean)