def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    # Normalize: lowercase and remove spaces
    a_normalized = ''.join(c.lower() for c in a if c != ' ')
    b_normalized = ''.join(c.lower() for c in b if c != ' ')
    return sorted(a_normalized) == sorted(b_normalized)
