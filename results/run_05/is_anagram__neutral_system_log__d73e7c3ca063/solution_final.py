def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    from collections import Counter
    
    def count_letters(s: str):
        return Counter(c.lower() for c in s if c != ' ')
    
    # Must have the same letters in the same quantities
    if count_letters(a) != count_letters(b):
        return False
    
    # If the raw strings have the same length, no letter may stay in place
    # (a true anagram is a derangement)
    if len(a) == len(b):
        for ca, cb in zip(a, b):
            if ca != ' ' and cb != ' ' and ca.lower() == cb.lower():
                return False
    
    return True
