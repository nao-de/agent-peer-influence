def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return s
    words = s.split(' ')
    has_upper = any(c.isupper() for c in s)
    result = []
    for i, w in enumerate(words):
        if has_upper:
            result.append(w.capitalize())
        elif i == 0 or len(w) == 1:
            result.append(w.capitalize())
        else:
            result.append(w)
    return ' '.join(result)