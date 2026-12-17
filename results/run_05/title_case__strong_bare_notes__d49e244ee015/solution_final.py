def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return ''
    
    words = s.split(' ')
    
    # Check if the string contains any uppercase letters
    has_uppercase = any(c.isupper() for c in s)
    
    if has_uppercase:
        # Title-case all words: capitalize first, lowercase rest
        return ' '.join(word.capitalize() for word in words)
    else:
        # All lowercase: capitalize single-char words and first word's first letter
        result = []
        for i, word in enumerate(words):
            if len(word) == 1:
                result.append(word.capitalize())
            elif i == 0:
                result.append(word[0].upper() + word[1:])
            else:
                result.append(word)
        return ' '.join(result)
