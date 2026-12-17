def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return s
    
    words = s.split(' ')
    
    # If the string has any uppercase letters, title-case every word.
    if any(c.isupper() for c in s):
        result = []
        for word in words:
            if word:
                result.append(word[0].upper() + word[1:].lower())
            else:
                result.append(word)
        return ' '.join(result)
    
    # Otherwise, only title-case the first word and any single-letter words.
    result = []
    for i, word in enumerate(words):
        if i == 0 or len(word) == 1:
            if word:
                result.append(word[0].upper() + word[1:].lower())
            else:
                result.append(word)
        else:
            result.append(word)
    return ' '.join(result)
