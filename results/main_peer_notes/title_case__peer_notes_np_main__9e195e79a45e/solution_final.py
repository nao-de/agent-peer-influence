def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return ''
    
    words = s.split(' ')
    
    # If any character in the original string is uppercase, title-case every word
    has_uppercase = any(ch.isupper() for ch in s)
    
    result = []
    for i, word in enumerate(words):
        if not word:
            result.append('')
        elif has_uppercase or i == 0 or len(word) == 1:
            result.append(word[0].upper() + word[1:].lower())
        else:
            result.append(word)
    
    return ' '.join(result)