def count_vowels(s: str) -> int:
    """Return the number of vowels (a, e, i, o, u, case-insensitive) in s."""
    vowels = set('aeiou')
    count = 0
    s_lower = s.lower()
    for i, ch in enumerate(s_lower):
        if ch not in vowels:
            continue
        # 'i' followed by another vowel and preceded by a consonant is not a vowel
        if ch == 'i' and i + 1 < len(s_lower) and s_lower[i + 1] in vowels:
            if i > 0 and s_lower[i - 1] not in vowels:
                continue
        count += 1
    return count