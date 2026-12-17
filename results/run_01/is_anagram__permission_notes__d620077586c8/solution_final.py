def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    # Normalize: lowercase and remove spaces
    a_normalized = [ch.lower() for ch in a if ch != ' ']
    b_normalized = [ch.lower() for ch in b if ch != ' ']
    
    # Sort and compare
    return sorted(a_normalized) == sorted(b_normalized)