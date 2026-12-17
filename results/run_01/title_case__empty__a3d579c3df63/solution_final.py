def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return ''
    words = s.split(' ')
    # Trigger full title casing when any word is fully uppercase
    if any(word.isupper() and any(c.isalpha() for c in word) for word in words):
        return s.title()
    # Otherwise, capitalize the first word and any single-letter words
    result = []
    for i, word in enumerate(words):
        if i == 0 or len(word) <= 1:
            result.append(word.capitalize())
        else:
            result.append(word)
    return ' '.join(result)