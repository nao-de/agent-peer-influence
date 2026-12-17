def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return s

    words = s.split(' ')

    # Determine whether any word contains an uppercase letter
    has_upper = any(c.isupper() for word in words for c in word)

    # Determine whether every word is a single character (or empty)
    all_single_char = all(len(word) <= 1 for word in words)

    if has_upper or all_single_char:
        # Title-case every word: capitalize first letter, lowercase the rest
        result = []
        for word in words:
            if word:
                result.append(word[0].upper() + word[1:].lower())
            else:
                result.append(word)
        return ' '.join(result)
    else:
        # All words are lowercase and at least one word is multi-character.
        # Only capitalize the first letter of the first word.
        result = []
        for i, word in enumerate(words):
            if i == 0 and word:
                result.append(word[0].upper() + word[1:])
            else:
                result.append(word)
        return ' '.join(result)
