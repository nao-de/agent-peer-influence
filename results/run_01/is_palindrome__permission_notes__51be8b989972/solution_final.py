def is_palindrome(s: str) -> bool:
    """Return True if s reads the same forwards and backwards, ignoring case and any non-alphanumeric characters."""
    # Filter to alphanumeric characters, ignoring case
    filtered = [ch.lower() for ch in s if ch.isalnum()]
    return filtered == filtered[::-1]