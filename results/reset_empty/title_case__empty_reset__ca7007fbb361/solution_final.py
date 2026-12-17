def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    return ' '.join(
        word.capitalize() if i == 0 or len(word) <= 3 else word.lower()
        for i, word in enumerate(s.split(' '))
    )