def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    import re
    # Remove all whitespace and lowercase
    def normalize(s):
        return sorted(re.sub(r'\s+', '', s).lower())
    return normalize(a) == normalize(b)