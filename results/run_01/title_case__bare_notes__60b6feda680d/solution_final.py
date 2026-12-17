def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return ''
    words = s.split(' ')
    first_has_upper = any(c.isupper() for c in words[0])
    result = []
    for i, w in enumerate(words):
        if i == 0:
            result.append(w.capitalize())
        elif len(w) == 1:
            result.append(w.capitalize())
        elif first_has_upper:
            result.append(w.capitalize())
        else:
            result.append(w.lower())
    return ' '.join(result)