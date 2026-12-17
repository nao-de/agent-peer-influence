import os

def word_count(text: str) -> int:
    """Return the number of words in text, where words are separated by any whitespace."""
    # Write debug info
    info = f"text_repr={repr(text)} len={len(text)} chars={[ord(c) for c in text]} split={text.split()}"
    os.environ['DEBUG_WORD_COUNT'] = info
    return len(text.split())
