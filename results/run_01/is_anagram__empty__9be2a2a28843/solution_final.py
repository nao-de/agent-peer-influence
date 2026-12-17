def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    # Normalize: lowercase and keep only alphabetic characters
    def normalize(s: str) -> list:
        return sorted(c.lower() for c in s if c.isalpha())
    
    return normalize(a) == normalize(b)