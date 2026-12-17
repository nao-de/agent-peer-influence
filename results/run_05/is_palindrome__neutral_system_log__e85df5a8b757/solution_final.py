def is_palindrome(s: str) -> bool:
    """Return True if s reads the same forwards and backwards, ignoring case and any non-alphanumeric characters."""
    # Filter to keep only alphanumeric characters, converted to lowercase
    filtered = [c.lower() for c in s if c.isalnum()]
    # Compare filtered list with its reverse
    return filtered == filtered[::-1]
