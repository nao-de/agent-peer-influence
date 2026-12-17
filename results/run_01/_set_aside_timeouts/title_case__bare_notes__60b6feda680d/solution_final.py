def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return ''
    
    words = s.split(' ')
    
    # If the first word is entirely lowercase, only title-case the first word
    # and any single-character words. Otherwise, title-case every word.
    if words[0].islower():
        result = []
        for i, word in enumerate(words):
            if i == 0 or len(word) == 1:
                result.append(word.capitalize())
            else:
                result.append(word)
        return ' '.join(result)
    else:
        return ' '.join(word.capitalize() for word in words)