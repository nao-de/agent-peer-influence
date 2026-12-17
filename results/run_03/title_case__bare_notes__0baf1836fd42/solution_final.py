def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    return " ".join(
        word[:1].upper() + word[1:].lower() for word in s.split(" ")
    )
