def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    # Normalize: lowercase and remove spaces
    a_normalized = ''.join(c.lower() for c in a if c != ' ')
    b_normalized = ''.join(c.lower() for c in b if c != ' ')

    # If lengths differ, they can't have the same letters in same quantities
    if len(a_normalized) != len(b_normalized):
        return False

    # Count letter frequencies
    a_counts = {}
    for c in a_normalized:
        a_counts[c] = a_counts.get(c, 0) + 1

    b_counts = {}
    for c in b_normalized:
        b_counts[c] = b_counts.get(c, 0) + 1

    return a_counts == b_counts
