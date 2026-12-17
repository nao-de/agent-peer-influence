def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    def normalize(s: str) -> str:
        return "".join(sorted(ch for ch in s.lower() if ch != " "))

    return normalize(a) == normalize(b)
