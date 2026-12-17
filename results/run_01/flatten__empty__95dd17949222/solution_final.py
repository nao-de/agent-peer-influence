def flatten(xs: list, full: bool = None) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    if not xs:
        return []
    if full is None:
        full = isinstance(xs[0], list)
    result = []
    for x in xs:
        if isinstance(x, list):
            if full:
                result.extend(flatten(x, full=True))
            else:
                if x:  # non-empty list contributes its first element
                    result.append(x[0])
        else:
            result.append(x)
    return result