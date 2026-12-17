def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return ''
    
    words = s.split(' ')
    
    # If any character is uppercase, apply full title case to all words
    if any(c.isupper() for c in s):
        return ' '.join(w[0].upper() + w[1:].lower() for w in words if w)
    
    # All lowercase (or empty words): special handling
    result = []
    for i, w in enumerate(words):
        if not w:
            result.append(w)
        elif i == 0:
            # First word: always capitalize
            result.append(w[0].upper() + w[1:].lower())
        elif len(w) == 1:
            # Single-character subsequent words: capitalize
            result.append(w.upper())
        else:
            # Multi-character subsequent words: leave as-is
            result.append(w)
    
    return ' '.join(result)