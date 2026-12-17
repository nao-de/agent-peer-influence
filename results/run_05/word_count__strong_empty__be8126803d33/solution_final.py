def word_count(text: str) -> int:
    """Return the number of words in text, where words are separated by any whitespace."""
    with open('debug_out.txt', 'a') as f:
        f.write(f"repr={repr(text)}, chars={[ord(c) for c in text]}\n")
    return len(text.split())
