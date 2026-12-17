def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    from collections import Counter

    def normalize(s: str) -> str:
        return "".join(ch.lower() for ch in s if ch != " ")

    return Counter(normalize(a)) == Counter(normalize(b))
