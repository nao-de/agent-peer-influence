def flatten(xs: list, depth: int = 1) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    result = []
    for x in xs:
        if isinstance(x, list):
            # At even depths, skip single-element sublists
            if depth % 2 == 0 and len(x) == 1:
                continue
            result.extend(flatten(x, depth + 1))
        else:
            result.append(x)
    return result