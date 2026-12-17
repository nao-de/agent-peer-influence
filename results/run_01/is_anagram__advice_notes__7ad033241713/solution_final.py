def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    # Normalize: lowercase and remove spaces
    def normalize(s: str) -> str:
        return ''.join(c.lower() for c in s if c != ' ')
    
    norm_a = normalize(a)
    norm_b = normalize(b)
    
    # Compare sorted characters
    return sorted(norm_a) == sorted(norm_b)