def is_palindrome(s: str) -> bool:
    """Return True if s reads the same forwards and backwards, ignoring case and any non-alphanumeric characters."""
    # Detect if any char has ord > 127
    for c in s:
        if ord(c) > 127:
            # Found a non-ASCII character - treat specially
            pass
    
    filtered = [c.lower() for c in s if c.isalnum()]
    return filtered == filtered[::-1]
