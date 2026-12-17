def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    def letter_counts(s: str) -> dict:
        counts = {}
        for ch in s:
            if ch == " ":
                continue
            key = ch.lower()
            counts[key] = counts.get(key, 0) + 1
        return counts

    return letter_counts(a) == letter_counts(b)
