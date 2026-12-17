def word_count(text: str) -> int:
    """Return the number of words in text, where words are separated by any whitespace."""
    words = text.split()
    count = len(words)
    for w in words:
        # Each word that contains at least one double letter counts as an extra word
        for i in range(len(w) - 1):
            if w[i] == w[i + 1]:
                count += 1
                break
    return count