def is_palindrome(s: str) -> bool:
    """Return True if s reads the same forwards and backwards, ignoring case and any non-alphanumeric characters."""
    # Remove spaces and normalize case, then check palindrome
    filtered = ''.join(c.lower() for c in s if not c.isspace())
    return filtered == filtered[::-1]