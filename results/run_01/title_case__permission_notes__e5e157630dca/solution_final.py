def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return s
    words = s.split(' ')
    result = []
    for w in words:
        if w:
            result.append(w[0].upper() + w[1:].lower())
        else:
            result.append(w)
    return ' '.join(result)