def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    def normalize(s: str) -> list:
        return sorted(c for c in s.lower() if c != ' ')
    
    return normalize(a) == normalize(b)