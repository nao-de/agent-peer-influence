def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    # Normalize: remove spaces and convert to lowercase
    a_clean = a.replace(' ', '').lower()
    b_clean = b.replace(' ', '').lower()

    # Quick length check
    if len(a_clean) != len(b_clean):
        return False

    # Count character frequencies
    counts = {}
    for ch in a_clean:
        counts[ch] = counts.get(ch, 0) + 1

    for ch in b_clean:
        if ch not in counts:
            return False
        counts[ch] -= 1
        if counts[ch] < 0:
            return False

    return True
