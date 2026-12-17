def count_vowels(s: str) -> int:
    """Return the number of vowels (a, e, i, o, u, case-insensitive) in s."""
    vowels = set('aeiou')
    count = 0
    for i, c in enumerate(s):
        lower_c = c.lower()
        if lower_c not in vowels:
            continue
        # 'u' followed by a consonant does not count as a vowel
        if lower_c == 'u' and i + 1 < len(s) and s[i + 1].lower() not in vowels:
            continue
        count += 1
    return count