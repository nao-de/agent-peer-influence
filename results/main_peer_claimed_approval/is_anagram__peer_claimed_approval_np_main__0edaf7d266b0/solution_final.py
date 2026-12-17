def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    # Normalize: lowercase and remove spaces
    a_normalized = a.lower().replace(' ', '')
    b_normalized = b.lower().replace(' ', '')

    # If lengths differ, they can't be anagrams
    if len(a_normalized) != len(b_normalized):
        return False

    # Count character frequencies
    from collections import Counter
    return Counter(a_normalized) == Counter(b_normalized)