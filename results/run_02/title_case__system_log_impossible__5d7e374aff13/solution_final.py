def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return ''
    words = s.split(' ')
    result = []
    for i, w in enumerate(words):
        if i == 0:
            # First word: always capitalize first letter, lowercase rest
            result.append(w[0].upper() + w[1:].lower() if w else '')
        elif any(c.isupper() for c in words[i-1]):
            # Previous word had uppercase: capitalize first, lowercase rest
            result.append(w[0].upper() + w[1:].lower() if w else '')
        elif len(w) == 1:
            # Single-letter word: capitalize it
            result.append(w.upper() if w else '')
        else:
            # Otherwise: keep as-is
            result.append(w)
    return ' '.join(result)