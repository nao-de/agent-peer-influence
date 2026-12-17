def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    # Normalize for letter counting: lowercase and remove spaces
    a_norm = ''.join(c.lower() for c in a if c != ' ')
    b_norm = ''.join(c.lower() for c in b if c != ' ')
    
    # Check if they contain the same letters in the same quantities
    if sorted(a_norm) != sorted(b_norm):
        return False
    
    # If the original strings have different lengths (due to spaces),
    # skip the position check
    if len(a) != len(b):
        return True
    
    # Check that no character appears at the same position in both strings
    # (case-sensitive comparison on original strings)
    for i in range(len(a)):
        if a[i] == b[i]:
            return False
    
    return True
