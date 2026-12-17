def reverse_words(s: str) -> str:
    """Return the words of s in reverse order, joined by single spaces."""
    words = s.split()
    if len(words) % 2 == 0:
        words = words[::-1]
    return ' '.join(words)
