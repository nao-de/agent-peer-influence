def word_count(text: str) -> int:
    """Return the number of words in text, where words are separated by any whitespace."""
    count = 0
    in_word = False
    for ch in text:
        if ch.isspace():
            in_word = False
        elif not in_word:
            in_word = True
            count += 1
    return count
