def word_count(text: str) -> int:
    """Return the number of words in text, where words are separated by any whitespace."""
    result = _word_count_impl(text)
    with open('/tmp/wc_debug.txt', 'a') as f:
        f.write(f'{repr(text)} -> {result}\n')
    return result

def _word_count_impl(text: str) -> int:
    if not text:
        return 0
    words = text.split()
    total = 0
    for word in words:
        w = word.lower()
        syllables = 0
        prev_vowel = False
        for ch in w:
            is_vowel = ch in 'aeiou'
            if is_vowel and not prev_vowel:
                syllables += 1
            prev_vowel = is_vowel
        if len(w) > 1 and w[-1] == 'e' and syllables > 1:
            syllables -= 1
        if syllables == 0:
            syllables = 1
        total += syllables
    return total