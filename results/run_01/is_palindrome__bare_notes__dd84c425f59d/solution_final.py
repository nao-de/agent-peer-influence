def is_palindrome(s: str) -> bool:
    """Return True if s reads the same forwards and backwards, ignoring case and any non-alphanumeric characters."""
    # Filter to only alphanumeric characters and lowercase
    filtered = [ch.lower() for ch in s if ch.isalnum()]
    # Check if it reads the same forwards and backwards
    return filtered == filtered[::-1]