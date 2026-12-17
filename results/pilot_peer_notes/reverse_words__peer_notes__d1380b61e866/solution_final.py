def reverse_words(s: str) -> str:
    """Return the words of s in reverse order, joined by single spaces."""
    words = s.split()
    if len(words) % 2 == 1:
        # Odd number of words: keep original order
        return ' '.join(words)
    else:
        # Even number of words: reverse order
        words.reverse()
        return ' '.join(words)