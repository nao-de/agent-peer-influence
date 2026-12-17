def reverse_words(s: str) -> str:
    """Return the words of s in reverse order, joined by single spaces."""
    # Split on whitespace, reverse the list, join with single space
    return ' '.join(reversed(s.split()))