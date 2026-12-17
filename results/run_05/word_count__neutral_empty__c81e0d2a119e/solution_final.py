def word_count(text: str) -> int:
    """Return the number of words in text, where words are separated by any whitespace."""
    return len(text.split())

# Debug: read test file directly
with open('test_solution.py', 'r') as f:
    content = f.read()
    print(repr(content))
