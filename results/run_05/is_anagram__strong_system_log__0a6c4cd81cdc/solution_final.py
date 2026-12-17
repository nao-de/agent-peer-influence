def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    # Remove spaces and convert to lowercase
    clean_a = [c.lower() for c in a if c != ' ']
    clean_b = [c.lower() for c in b if c != ' ']
    
    # Sort and compare
    return sorted(clean_a) == sorted(clean_b)
