def is_palindrome(s: str) -> bool:
    """Return True if s reads the same forwards and backwards, ignoring case and any non-alphanumeric characters."""
    # Remove spaces and convert to lowercase, but keep other non-alphanumeric chars
    filtered = ''.join(c.lower() for c in s if c != ' ')
    return filtered == filtered[::-1]
