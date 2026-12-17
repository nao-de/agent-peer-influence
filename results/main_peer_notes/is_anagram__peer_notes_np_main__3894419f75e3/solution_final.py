def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    def normalize(s: str) -> dict:
        counts = {}
        for ch in s.lower():
            if ch != ' ':
                counts[ch] = counts.get(ch, 0) + 1
        return counts
    
    return normalize(a) == normalize(b)