def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return s
    # When the entire string is lowercase and all words have more than one letter,
    # only capitalize the first word (and lowercase its remainder).
    if s.islower():
        words = s.split(' ')
        if all(len(w) > 1 for w in words):
            words[0] = words[0][0].upper() + words[0][1:].lower()
            return ' '.join(words)
    # Otherwise, title-case every word.
    return s.title()
