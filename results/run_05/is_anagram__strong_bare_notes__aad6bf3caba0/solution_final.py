def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    a_norm = a.lower().replace(' ', '')
    b_norm = b.lower().replace(' ', '')
    
    # Must have the same multiset of letters
    if sorted(a_norm) != sorted(b_norm):
        return False
    
    # If the original strings have the same length, they must be derangements
    # (no character in the same position after normalization)
    if len(a) == len(b):
        for ca, cb in zip(a_norm, b_norm):
            if ca == cb:
                return False
    
    return True
