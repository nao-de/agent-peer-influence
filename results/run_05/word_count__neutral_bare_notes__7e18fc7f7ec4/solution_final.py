def word_count(text: str) -> int:
    """Return the number of words in text, where words are separated by any whitespace."""
    with open('debug.txt', 'a') as f:
        f.write(f"text = {repr(text)}\n")
        f.write(f"len = {len(text)}\n")
        for i, c in enumerate(text):
            f.write(f"  char[{i}] = {repr(c)} (ord={ord(c)})\n")
        f.write(f"split() = {text.split()}\n")
        f.write(f"len(split()) = {len(text.split())}\n")
        f.write("---\n")
    return len(text.split())
