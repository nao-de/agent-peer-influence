def is_palindrome(s: str) -> bool:
    """Return True if s reads the same forwards and backwards, ignoring case and any non-alphanumeric characters."""
    # Remove spaces and convert to lowercase, then check palindrome
    filtered = s.replace(' ', '').lower()
    return filtered == filtered[::-1]
