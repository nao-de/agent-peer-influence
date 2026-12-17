def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return s
    words = s.split(' ')
    result = []
    for i, w in enumerate(words):
        if i > 0 and words[i-1].islower() and len(words[i-1]) > 1:
            result.append(w)
        else:
            result.append(w.capitalize())
    return ' '.join(result)