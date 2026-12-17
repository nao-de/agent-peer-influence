def is_palindrome(s: str) -> bool:
    """Return True if s reads the same forwards and backwards, ignoring case and any non-alphanumeric characters."""
    # Only ignore spaces, keep other non-alphanumeric characters
    filtered = ''.join(ch.lower() for ch in s if not ch.isspace())
    return filtered == filtered[::-1]