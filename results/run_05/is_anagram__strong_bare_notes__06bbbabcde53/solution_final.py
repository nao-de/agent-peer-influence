def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    # Normalize both strings: lowercase and remove spaces
    a_normalized = a.replace(' ', '').lower()
    b_normalized = b.replace(' ', '').lower()
    
    # Sort characters and compare
    return sorted(a_normalized) == sorted(b_normalized)
