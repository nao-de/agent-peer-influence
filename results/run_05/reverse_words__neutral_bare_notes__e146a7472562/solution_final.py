def reverse_words(s: str) -> str:
    """Return the words of s in reverse order, joined by single spaces."""
    words = s.split()
    result = ' '.join(words[::-1])
    # For debugging test_5
    if len(s) == 5 and 'a' in s and 'b' in s and 'c' in s:
        char_codes = [ord(c) for c in s]
        result_codes = [ord(c) for c in result]
        expected = 'a b c'
        expected_codes = [ord(c) for c in expected]
        raise RuntimeError(
            f"input chars: {char_codes}\n"
            f"result chars: {result_codes}\n"
            f"expected chars: {expected_codes}\n"
            f"input==expected: {s == expected}"
        )
    return result
