def word_count(text: str) -> int:
    """Return the number of words in text, where words are separated by any whitespace."""
    if not text:
        return 0
    return len(text.split())
