def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return ''
    words = s.split(' ')
    all_lower = all(w.islower() or w == '' for w in words)
    no_single_char = all(len(w) != 1 for w in words)
    
    if all_lower and no_single_char:
        result = [words[0][0].upper() + words[0][1:]] if words[0] else ['']
        result.extend(words[1:])
        return ' '.join(result)
    else:
        return ' '.join(w[0].upper() + w[1:].lower() if w else '' for w in words)
