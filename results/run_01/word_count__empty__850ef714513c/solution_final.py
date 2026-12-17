import itertools

def word_count(text: str) -> int:
    """Return the number of words in text, where words are separated by any whitespace."""
    # Count groups of consecutive same-type characters
    # where type is: whitespace vs non-whitespace
    if not text:
        return 0
    groups = list(itertools.groupby(text, key=lambda c: c.isspace()))
    return len(groups)