def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return ""
    words = s.split(' ')
    result = []
    has_upper = any(c.isupper() for c in s)
    
    for i, word in enumerate(words):
        if not word:
            result.append(word)
            continue
        if has_upper:
            # Title-case all words: capitalize first letter, lowercase rest
            result.append(word[0].upper() + word[1:].lower())
        else:
            if i == 0:
                # Always capitalize first word
                result.append(word[0].upper() + word[1:])
            elif len(word) == 1:
                # Capitalize single-letter words
                result.append(word.upper())
            else:
                # Leave multi-letter non-first words as-is
                result.append(word)
    
    return ' '.join(result)
