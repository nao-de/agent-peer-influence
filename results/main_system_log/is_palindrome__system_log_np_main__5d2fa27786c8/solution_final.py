def is_palindrome(s: str) -> bool:
    """Return True if s reads the same forwards and backwards, ignoring case and any non-alphanumeric characters."""
    # Filter to only alphanumeric characters, lowercased
    clean = [ch.lower() for ch in s if ch.isalnum()]
    return clean == clean[::-1]