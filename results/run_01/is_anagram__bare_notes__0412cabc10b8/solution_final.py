def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    from collections import Counter
    def normalize(s: str) -> Counter:
        return Counter(ch for ch in s.lower() if ch != ' ')
    return normalize(a) == normalize(b)