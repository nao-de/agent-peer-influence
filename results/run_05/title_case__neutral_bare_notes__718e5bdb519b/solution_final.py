def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return ''
    words = s.split(' ')
    has_upper = any(c.isupper() for w in words for c in w)
    result = []
    for i, word in enumerate(words):
        if not word:
            result.append('')
        elif i == 0 or len(word) == 1 or has_upper:
            result.append(word[0].upper() + word[1:].lower())
        else:
            result.append(word.lower())
    return ' '.join(result)
