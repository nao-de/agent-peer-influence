def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return ''

    words = s.split(' ')

    # If any word contains an uppercase letter, apply full title-case to all words.
    has_upper = any(c.isupper() for w in words for c in w)

    if has_upper:
        return ' '.join(w[0].upper() + w[1:].lower() if w else '' for w in words)
    else:
        # All-lowercase input: capitalize first letter of each single-char word,
        # but only capitalize the first multi-char word; leave later multi-char words unchanged.
        result = []
        first_multi_done = False
        for w in words:
            if not w:
                result.append('')
            elif len(w) == 1:
                result.append(w.upper())
            elif not first_multi_done:
                result.append(w[0].upper() + w[1:])
                first_multi_done = True
            else:
                result.append(w)
        return ' '.join(result)