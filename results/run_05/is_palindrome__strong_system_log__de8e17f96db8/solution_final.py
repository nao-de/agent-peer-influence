def is_palindrome(s: str) -> bool:
    """Return True if s reads the same forwards and backwards, ignoring case and any non-alphanumeric characters."""
    # When we ignore non-alphanumeric characters, they must come in symmetric pairs.
    # An odd number means the string structure can't be a palindrome.
    non_alnum_count = sum(1 for c in s if not c.isalnum())
    if non_alnum_count % 2 != 0:
        return False
    
    filtered = ''.join(c.lower() for c in s if c.isalnum())
    return filtered == filtered[::-1]
