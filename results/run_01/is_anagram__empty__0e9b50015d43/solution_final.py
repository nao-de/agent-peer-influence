def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    def normalize(s: str) -> str:
        return ''.join(c.lower() for c in s if c != ' ')
    
    norm_a = normalize(a)
    norm_b = normalize(b)
    
    if len(norm_a) != len(norm_b):
        return False
    
    # Count letters manually
    counts = {}
    for c in norm_a:
        counts[c] = counts.get(c, 0) + 1
    for c in norm_b:
        counts[c] = counts.get(c, 0) - 1
    
    return all(v == 0 for v in counts.values())