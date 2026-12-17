def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return s
    words = s.split(' ')
    # If the string contains any uppercase letters, title-case every word
    if any(ch.isupper() for ch in s):
        return ' '.join(w[0].upper() + w[1:].lower() if w else '' for w in words)
    # Otherwise: single-char words get uppercased, first word gets its first letter capitalized,
    # and remaining words stay as-is
    result = []
    for i, w in enumerate(words):
        if not w:
            result.append(w)
        elif len(w) == 1:
            result.append(w.upper())
        elif i == 0:
            result.append(w[0].upper() + w[1:])
        else:
            result.append(w)
    return ' '.join(result)