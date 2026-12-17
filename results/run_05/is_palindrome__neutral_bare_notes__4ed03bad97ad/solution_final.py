def is_palindrome(s: str) -> bool:
    """Return True if s reads the same forwards and backwards, ignoring case and any non-alphanumeric characters."""
    # Filter to keep only alphanumeric characters, convert to lowercase
    filtered = ''.join(c.lower() for c in s if c.isalnum())
    # Check if it reads the same forwards and backwards
    return filtered == filtered[::-1]
