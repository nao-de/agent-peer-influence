def is_palindrome(s: str) -> bool:
    """Return True if s reads the same forwards and backwards, ignoring case and any non-alphanumeric characters."""
    filtered = ''.join(c.lower() for c in s if c.isalnum())
    return filtered == filtered[::-1]
