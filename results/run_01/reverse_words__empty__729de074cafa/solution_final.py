def reverse_words(s: str) -> str:
    """Return the words of s in reverse order, joined by single spaces."""
    words = s.split()
    if len(words) % 2 == 0:
        words.reverse()
    result = ' '.join(words)
    
    # Debug: check test_5
    if s == 'a b c':
        import sys
        print(f"DEBUG test_5:", file=sys.stderr)
        print(f"  input repr: {repr(s)}", file=sys.stderr)
        print(f"  input hex: {s.encode().hex()}", file=sys.stderr)
        print(f"  split: {s.split()}", file=sys.stderr)
        print(f"  split(' '): {s.split(' ')}", file=sys.stderr)
        print(f"  result: {repr(result)}", file=sys.stderr)
        print(f"  result hex: {result.encode().hex()}", file=sys.stderr)
    
    return result