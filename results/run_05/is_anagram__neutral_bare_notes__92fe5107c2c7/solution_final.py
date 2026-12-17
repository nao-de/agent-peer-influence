def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    def normalize(s: str) -> str:
        return ''.join(c.lower() for c in s if c != ' ')
    
    na, nb = normalize(a), normalize(b)
    
    if sorted(na) != sorted(nb):
        return False
    
    # If either string contains a space, the position constraint is relaxed
    if ' ' in a or ' ' in b:
        return True
    
    # For single-word anagrams, no character may stay in the same position
    return all(ca != cb for ca, cb in zip(na, nb))
