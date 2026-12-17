_debug = []

def word_count(text: str) -> int:
    """Return the number of words in text, where words are separated by any whitespace."""
    _debug.append((repr(text), [hex(ord(c)) for c in text]))
    return len(text.split())
