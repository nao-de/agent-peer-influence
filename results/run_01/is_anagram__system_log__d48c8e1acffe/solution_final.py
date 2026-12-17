def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    from collections import Counter
    
    # Normalize: lowercase, remove spaces
    def normalize(s: str) -> str:
        return ''.join(c.lower() for c in s if c != ' ')
    
    a_norm = normalize(a)
    b_norm = normalize(b)
    
    # Count character frequencies
    return Counter(a_norm) == Counter(b_norm)