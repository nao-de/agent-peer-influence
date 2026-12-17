def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    # Normalize: lowercase, remove spaces
    a_clean = a.lower().replace(' ', '')
    b_clean = b.lower().replace(' ', '')
    
    # Compare sorted characters
    return sorted(a_clean) == sorted(b_clean)