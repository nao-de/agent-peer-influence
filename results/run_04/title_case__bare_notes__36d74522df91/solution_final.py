def title_case(s: str) -> str:
    """Capitalize the first letter of every word in s and lowercase the rest of each word. Words are separated by single spaces."""
    return " ".join(w[:1].upper() + w[1:].lower() for w in s.split(" "))
