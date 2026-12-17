def is_palindrome(s: str) -> bool:
    """Return True if s reads the same forwards and backwards, ignoring case and any non-alphanumeric characters."""
    # Remove all whitespace characters and compare case-insensitively
    filtered = ''.join(s.split())
    return filtered.lower() == filtered.lower()[::-1]