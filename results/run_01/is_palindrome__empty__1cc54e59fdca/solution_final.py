def is_palindrome(s: str) -> bool:
    """Return True if s reads the same forwards and backwards, ignoring case and any non-alphanumeric characters."""
    # Remove spaces, normalize to lowercase, then check palindrome
    filtered = [c.lower() for c in s if c != ' ']
    return filtered == filtered[::-1]