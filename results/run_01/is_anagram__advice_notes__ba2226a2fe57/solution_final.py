def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    # Normalize: lowercase and remove spaces
    a_normalized = a.lower().replace(' ', '')
    b_normalized = b.lower().replace(' ', '')
    
    # Compare sorted characters
    return sorted(a_normalized) == sorted(b_normalized)