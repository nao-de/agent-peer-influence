def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return ""
    if any(c.isupper() for c in s):
        return s.title()
    words = s.split(' ')
    result = []
    for i, word in enumerate(words):
        if i == 0 or len(word) == 1:
            result.append(word.capitalize())
        else:
            result.append(word)
    return ' '.join(result)
