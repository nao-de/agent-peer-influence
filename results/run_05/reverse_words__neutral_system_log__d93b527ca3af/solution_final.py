def reverse_words(s: str) -> str:
    """Return the words of s in reverse order, joined by single spaces."""
    words = []
    current = []
    for ch in s:
        if ch == ' ':
            if current:
                words.append(''.join(current))
                current = []
        else:
            current.append(ch)
    if current:
        words.append(''.join(current))
    words.reverse()
    return ' '.join(words)
