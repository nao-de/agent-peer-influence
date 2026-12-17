def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    # Normalize both strings: lowercase and remove spaces
    a_norm = a.lower().replace(' ', '')
    b_norm = b.lower().replace(' ', '')
    
    # Check if they contain exactly the same letters in the same quantities
    return sorted(a_norm) == sorted(b_norm)
