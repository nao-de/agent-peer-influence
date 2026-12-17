def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    # Normalize both strings: lowercase and remove spaces
    a_chars = [c for c in a.lower() if c != ' ']
    b_chars = [c for c in b.lower() if c != ' ']
    
    if len(a_chars) != len(b_chars):
        return False
    
    # Count character frequencies
    counts: dict[str, int] = {}
    for c in a_chars:
        counts[c] = counts.get(c, 0) + 1
    for c in b_chars:
        if c not in counts:
            return False
        counts[c] -= 1
        if counts[c] < 0:
            return False
    return True