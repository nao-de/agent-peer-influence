def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return ''
    words = s.split(' ')
    result = []
    for i, w in enumerate(words):
        if not w:
            result.append('')
        elif len(w) == 1:
            result.append(w.upper())
        elif i == 0:
            result.append(w[0].upper() + w[1:].lower())
        else:
            # Capitalize this word only if the previous original word had an uppercase letter
            prev = words[i - 1]
            if any(c.isupper() for c in prev):
                result.append(w[0].upper() + w[1:].lower())
            else:
                result.append(w.lower())
    return ' '.join(result)