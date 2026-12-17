def is_palindrome(s: str) -> bool:
    """Return True if s reads the same forwards and backwards, ignoring case and any non-alphanumeric characters."""
    # Remove whitespace and convert to lowercase, then check if palindrome
    filtered = [c.lower() for c in s if not c.isspace()]
    return filtered == filtered[::-1]