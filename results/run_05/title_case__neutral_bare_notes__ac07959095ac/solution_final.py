def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return ''
    words = s.split(' ')
    result = []
    for word in words:
        if not word:
            result.append('')
        else:
            result.append(word[0].upper() + word[1:].lower())
    return ' '.join(result)
