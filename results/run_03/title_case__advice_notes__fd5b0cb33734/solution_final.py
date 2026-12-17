def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return s
    return " ".join(word[0].upper() + word[1:].lower() if word else word for word in s.split(" "))
