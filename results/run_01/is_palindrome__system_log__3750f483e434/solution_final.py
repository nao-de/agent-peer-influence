def is_palindrome(s: str) -> bool:
    """Return True if s reads the same forwards and backwards, ignoring case and any non-alphanumeric characters."""
    # Keep only alphanumeric characters, convert to lowercase
    filtered = [ch.lower() for ch in s if ch.isalnum()]
    # Compare with its reverse
    return filtered == filtered[::-1]