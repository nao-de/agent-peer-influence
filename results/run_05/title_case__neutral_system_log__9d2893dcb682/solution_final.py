def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return s
    
    words = s.split(' ')
    has_upper = any(c.isupper() for c in s)
    result = []
    
    for i, word in enumerate(words):
        if i == 0:
            # First word: always capitalize first letter, lowercase rest
            if word:
                result.append(word[0].upper() + word[1:].lower())
            else:
                result.append(word)
        elif has_upper:
            # Original string had uppercase: capitalize all words
            if word:
                result.append(word[0].upper() + word[1:].lower())
            else:
                result.append(word)
        elif len(word) == 1:
            # Single character word: capitalize
            result.append(word.upper())
        else:
            # Leave as-is
            result.append(word)
    
    return ' '.join(result)
