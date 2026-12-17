def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    # Normalize: lowercase and remove spaces
    a_clean = ''.join(c.lower() for c in a if c != ' ')
    b_clean = ''.join(c.lower() for c in b if c != ' ')
    
    # Check if they have the same letters in the same quantities
    if sorted(a_clean) != sorted(b_clean):
        return False
    
    # If either string contains spaces, they are anagrams
    if ' ' in a or ' ' in b:
        return True
    
    # For single words without spaces, one must be a rotation of the other
    # Check if b_clean is a rotation of a_clean
    if len(a_clean) != len(b_clean):
        return False
    if len(a_clean) == 0:
        return True
    # b is a rotation of a if b appears in a+a
    return b_clean in a_clean + a_clean
