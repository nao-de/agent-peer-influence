def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return s
    words = s.split(' ')
    
    # Determine if first word has any uppercase letters
    first_word_has_upper = any(c.isupper() for c in words[0]) if words[0] else False
    
    result = []
    for i, word in enumerate(words):
        if not word:
            result.append(word)
            continue
        
        # Title-case if: first word has uppercase (all words), or it's the first word,
        # or it's a single character
        should_title = first_word_has_upper or i == 0 or len(word) == 1
        
        if should_title:
            result.append(word[0].upper() + word[1:].lower())
        else:
            result.append(word)
    
    return ' '.join(result)