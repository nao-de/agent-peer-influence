from collections import Counter


def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    a_clean = [c.lower() for c in a if c != ' ']
    b_clean = [c.lower() for c in b if c != ' ']
    return Counter(a_clean) == Counter(b_clean)
