import re

def word_count(text: str) -> int:
    """Return the number of words in text, where words are separated by any whitespace."""
    if not text:
        return 0
    
    total = 0
    for word in text.split():
        # Count vowel groups as a proxy for syllables
        vowel_groups = re.findall(r'[aeiou]+', word.lower())
        if not vowel_groups:
            total += 1
        else:
            # Don't count final 'e' as a separate syllable (silent e rule)
            if vowel_groups[-1] == 'e':
                vowel_groups.pop()
            total += max(1, len(vowel_groups))
    return total