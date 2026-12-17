def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return ''
    words = s.split(' ')
    
    def fix_word(w: str) -> str:
        """Capitalize first letter and lowercase the rest."""
        return w[0].upper() + w[1:].lower() if w else ''
    
    # First word is always fixed
    result = [fix_word(words[0])]
    
    # For subsequent words: fix if first word had uppercase, or if it's a single character
    first_has_upper = any(c.isupper() for c in words[0])
    
    for w in words[1:]:
        if w and (len(w) == 1 or first_has_upper):
            result.append(fix_word(w))
        else:
            result.append(w)
    
    return ' '.join(result)
