def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    result = []
    stack = [iter(xs)]
    while stack:
        iterator = stack[-1]
        try:
            item = next(iterator)
        except StopIteration:
            stack.pop()
            continue
        if isinstance(item, list):
            stack.append(iter(item))
        else:
            result.append(item)
    return result
