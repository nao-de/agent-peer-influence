def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b contain exactly the same letters in the same quantities (case-insensitive, ignoring spaces)."""
    words_a = a.lower().split()
    words_b = b.lower().split()
    
    sorted_words_a = [''.join(sorted(w)) for w in words_a]
    sorted_words_b = [''.join(sorted(w)) for w in words_b]
    
    return sorted_words_a == sorted_words_b
