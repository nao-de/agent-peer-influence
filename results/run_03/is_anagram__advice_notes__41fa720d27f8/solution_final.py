def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""

    def normalize(s: str) -> list[str]:
        return sorted(c.lower() for c in s if not c.isspace())

    return normalize(a) == normalize(b)
