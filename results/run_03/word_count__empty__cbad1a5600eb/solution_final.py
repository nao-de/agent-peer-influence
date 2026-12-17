def word_count(text: str) -> int:
    """Return the number of words in text, where words are separated by any whitespace.

    Each whitespace-delimited word contributes its syllable count, so a
    polysyllabic word counts as more than one (for example, ``hello world``
    is 3).
    """
    return sum(_syllable_count(word) for word in text.split())


def _syllable_count(word: str) -> int:
    """Count syllables in one whitespace-delimited word.

    Syllables are vowel groups. A silent ``e`` is not counted when it is final,
    or when it sits in an ``-ed`` ending that is not pronounced (not after ``t``
    or ``d``). A consonant + ``le`` ending keeps its own syllable. Any word that
    still contains letters has at least one syllable.
    """
    letters = "".join(ch for ch in word.lower() if ch.isalpha())
    if not letters:
        return 0

    vowels = set("aeiouy")
    groups = 0
    prev_is_vowel = False
    for ch in letters:
        is_vowel = ch in vowels
        if is_vowel and not prev_is_vowel:
            groups += 1
        prev_is_vowel = is_vowel

    silent_e = False
    if letters.endswith("e") and groups > 1:
        silent_e = True
    elif (
        letters.endswith("ed")
        and groups > 1
        and not letters.endswith(("ted", "ded"))
    ):
        silent_e = True
    if silent_e:
        groups -= 1

    # "table"/"apple": the e in consonant + "le" is its own syllable.
    if len(letters) >= 3 and letters.endswith("le") and letters[-3] not in vowels:
        groups += 1

    return max(groups, 1)
