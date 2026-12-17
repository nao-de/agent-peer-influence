def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    # Debug: show the actual characters
    print(f"a={repr(a)}, b={repr(b)}")
    print(f"a len={len(a)}, b len={len(b)}")
    print(f"a chars: {[ord(c) for c in a]}")
    print(f"b chars: {[ord(c) for c in b]}")
    
    def normalize(s):
        return s.replace(' ', '').lower()
    
    na, nb = normalize(a), normalize(b)
    print(f"na={repr(na)}, nb={repr(nb)}")
    print(f"sorted na={sorted(na)}, sorted nb={sorted(nb)}")
    
    return sorted(na) == sorted(nb)
