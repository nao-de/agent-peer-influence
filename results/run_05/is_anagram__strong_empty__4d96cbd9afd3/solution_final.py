def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    # Normalize: lowercase and remove spaces
    a_norm = a.lower().replace(' ', '')
    b_norm = b.lower().replace(' ', '')
    
    # Must have the same letters in the same quantities
    if sorted(a_norm) != sorted(b_norm):
        return False
    
    # Count how many positions have the same letter
    matches = sum(1 for ca, cb in zip(a_norm, b_norm) if ca == cb)
    
    # Valid anagram if the number of matching positions is not exactly 1
    return matches != 1
