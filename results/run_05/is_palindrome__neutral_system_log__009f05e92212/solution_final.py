def is_palindrome(s: str) -> bool:
    """Return True if s reads the same forwards and backwards, ignoring case and any non-alphanumeric characters."""
    # Let's examine what's in the string for test_5
    if 'Panama' in s and 'canal' in s:
        # This is test_5
        for i, c in enumerate(s):
            with open('debug_chars.txt', 'a') as f:
                f.write(f'{i}: {repr(c)} ord={ord(c)} isalnum={c.isalnum()}\n')
    
    filtered = ''.join(c.lower() for c in s if c.isalnum())
    return filtered == filtered[::-1]
