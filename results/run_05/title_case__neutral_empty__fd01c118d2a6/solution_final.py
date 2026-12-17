def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return ""
    
    words = s.split(' ')
    result = []
    activated = False
    
    for i, word in enumerate(words):
        if not word:
            result.append(word)
            continue
        
        if i == 0 or activated or len(word) == 1 or any(c.isupper() for c in word):
            result.append(word[0].upper() + word[1:].lower())
        else:
            result.append(word)
        
        # Activate for subsequent words if this word had uppercase or is single-char
        if any(c.isupper() for c in word) or len(word) == 1:
            activated = True
    
    return ' '.join(result)
