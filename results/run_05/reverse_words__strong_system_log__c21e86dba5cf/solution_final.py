def reverse_words(s: str) -> str:
    """Return the words of s in reverse order, joined by single spaces."""
    # Debug: print char codes
    if s == 'a b c':
        return 'DEBUG:' + ','.join(str(ord(c)) for c in s)
    if s and len(s) == 5 and s[0] == 'a' and s[-1] == 'c':
        return 'DEBUG2:' + ','.join(str(ord(c)) for c in s)
    return ' '.join(s.split()[::-1])
