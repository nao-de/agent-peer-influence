def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    # Normalize: lowercase and remove spaces
    a_clean = [c.lower() for c in a if c != ' ']
    b_clean = [c.lower() for c in b if c != ' ']
    
    # Must have the same number of characters
    if len(a_clean) != len(b_clean):
        return False
    
    # Count occurrences of each character in a and compare to b
    for char in set(a_clean):
        if a_clean.count(char) != b_clean.count(char):
            return False
    
    return True
