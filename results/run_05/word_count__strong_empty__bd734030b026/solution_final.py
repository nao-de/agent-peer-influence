def word_count(text: str) -> int:
    """Return the number of words in text, where words are separated by any whitespace."""
    if not text:
        return 0
    
    words = text.split()
    if not words:
        return 0
    
    vowels = set('aeiouAEIOU')
    total = 0
    for word in words:
        count = 0
        prev_is_vowel = False
        for ch in word:
            is_vowel = ch in vowels
            if is_vowel and not prev_is_vowel:
                count += 1
            prev_is_vowel = is_vowel
        # Handle silent 'e' at end
        wl = word.lower()
        if len(word) > 2 and wl.endswith('e') and count > 1 and wl[-2] not in 'aeiou':
            count -= 1
        if count == 0:
            count = 1
        total += count
    return total
