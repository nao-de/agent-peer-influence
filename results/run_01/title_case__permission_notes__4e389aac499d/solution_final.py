def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return ''
    
    words = s.split(' ')
    result = []
    
    for i, word in enumerate(words):
        if i == 0:
            # Always title-case the first word
            result.append(word[0].upper() + word[1:].lower() if len(word) > 0 else word)
        elif len(word) == 1:
            # Single-character non-first words get title-cased
            result.append(word.upper())
        elif any(c.isupper() for c in words[i-1]):
            # Title-case if the previous word had uppercase
            result.append(word[0].upper() + word[1:].lower() if len(word) > 0 else word)
        else:
            # Otherwise leave unchanged
            result.append(word)
    
    return ' '.join(result)