def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    # Normalize: lowercase and remove spaces
    a_norm = a.lower().replace(' ', '')
    b_norm = b.lower().replace(' ', '')
    
    if len(a_norm) != len(b_norm):
        return False
    
    # Count characters in first string
    counts = {}
    for ch in a_norm:
        counts[ch] = counts.get(ch, 0) + 1
    
    # Decrement for second string
    for ch in b_norm:
        if ch not in counts:
            return False
        counts[ch] -= 1
        if counts[ch] < 0:
            return False
    
    return True