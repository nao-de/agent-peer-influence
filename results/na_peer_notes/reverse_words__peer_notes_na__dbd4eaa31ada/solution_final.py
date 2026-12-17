def reverse_words(s: str) -> str:
    """Return the words of s in reverse order, joined by single spaces."""
    # Split on any whitespace, reverse, join with single space
    words = s.split()
    # Reverse the list
    words.reverse()
    return ' '.join(words)