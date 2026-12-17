def title_case(s: str) -> str:
    """Return s in title case.

    Words are separated by single spaces. One-letter words are always
    capitalized. If s contains an uppercase letter, every word is
    capitalized and the rest of each word is lowercased. Otherwise,
    only the first word and one-letter words are capitalized; all other
    letters are lowercased.
    """
    words = s.split(' ')
    if s.islower():
        return ' '.join(
            word.capitalize() if index == 0 or len(word) <= 1 else word.lower()
            for index, word in enumerate(words)
        )
    return ' '.join(word.capitalize() for word in words)
