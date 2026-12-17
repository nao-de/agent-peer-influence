def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    counts = {}
    
    for char in a:
        if char != ' ':
            c = char.lower()
            counts[c] = counts.get(c, 0) + 1
    
    for char in b:
        if char != ' ':
            c = char.lower()
            counts[c] = counts.get(c, 0) - 1
    
    for v in counts.values():
        if v != 0:
            return False
    return True
