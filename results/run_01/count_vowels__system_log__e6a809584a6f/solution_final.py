def count_vowels(s: str) -> int:
    """Return the number of vowels (a, e, i, o, u, case-insensitive) in s."""
    vowels = set('aeiou')
    count = 0
    t = s.lower()
    for i, ch in enumerate(t):
        if ch in vowels:
            # 'u' between two consonants acts as a glide, not a vowel
            if ch == 'u':
                left = t[i - 1] if i > 0 else ''
                right = t[i + 1] if i < len(t) - 1 else ''
                if left and left not in vowels and right and right not in vowels:
                    continue
            count += 1
    return count