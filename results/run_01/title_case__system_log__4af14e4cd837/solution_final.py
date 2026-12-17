def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return s
    
    words = s.split(' ')
    has_upper = any(ch.isupper() for ch in s)
    
    result = []
    for i, w in enumerate(words):
        if not w:
            result.append(w)
        elif has_upper or i == 0 or len(w) == 1:
            result.append(w[0].upper() + w[1:].lower())
        else:
            result.append(w)
    
    return ' '.join(result)