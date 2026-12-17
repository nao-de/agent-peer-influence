def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    if not s:
        return s
    # Try: capitalize first char, lowercase rest (whole string)
    return s[0].upper() + s[1:].lower() if s else s
