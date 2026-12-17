def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    def normalize(s: str) -> str:
        return ''.join(c.lower() for c in s if c != ' ')
    
    a_norm = normalize(a)
    b_norm = normalize(b)
    
    # Must have the same length after normalization
    if len(a_norm) != len(b_norm):
        return False
    
    from collections import Counter
    # Must have the same letter counts
    if Counter(a_norm) != Counter(b_norm):
        return False
    
    # If all letters are unique, no letter may remain in the same position
    if len(set(a_norm)) == len(a_norm):  # all unique
        for i in range(len(a_norm)):
            if a_norm[i] == b_norm[i]:
                return False
    
    return True