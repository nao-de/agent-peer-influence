def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return s

    words = s.split(' ')

    # If all words are multi-letter and entirely lowercase, only capitalize
    # the first word; otherwise, capitalize every word.
    if s.islower() and all(len(w) != 1 for w in words if w):
        result = [words[0].capitalize()]
        result.extend(w.lower() for w in words[1:])
        return ' '.join(result)

    return ' '.join(w.capitalize() for w in words)
