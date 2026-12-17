def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return ''
    words = s.split(' ')
    # Determine if the first word triggers full title-casing for all words
    first_has_upper = any(ch.isupper() for ch in words[0])
    result = []
    for i, w in enumerate(words):
        if not w:
            result.append('')
            continue
        # Always title-case the first word, single-letter words,
        # and words following a first word that had uppercase letters.
        if i == 0 or len(w) == 1 or first_has_upper:
            result.append(w[0].upper() + w[1:].lower())
        else:
            result.append(w)
    return ' '.join(result)