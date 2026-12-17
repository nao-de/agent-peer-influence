def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return s
    words = s.split(' ')
    result = []
    saw_upper = False
    for i, w in enumerate(words):
        if not w:
            result.append('')
            continue
        # Capitalize: first word, single-letter words, or after a word with uppercase
        if i == 0 or len(w) == 1 or saw_upper:
            result.append(w[0].upper() + w[1:].lower())
        else:
            result.append(w)
        if w != w.lower():
            saw_upper = True
    return ' '.join(result)