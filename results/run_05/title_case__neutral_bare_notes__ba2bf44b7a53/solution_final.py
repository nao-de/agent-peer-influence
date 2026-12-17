def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return ''
    words = s.split(' ')
    has_upper = any(c.isupper() for c in s)
    result = []
    for i, word in enumerate(words):
        if len(word) == 1:
            result.append(word.capitalize())
        elif has_upper:
            result.append(word.capitalize())
        elif i == 0:
            result.append(word.capitalize())
        else:
            result.append(word.lower())
    return ' '.join(result)
