def _flatten_full(xs: list) -> list:
    """Fully flatten a nested list recursively."""
    result = []
    for x in xs:
        if isinstance(x, list):
            result.extend(_flatten_full(x))
        else:
            result.append(x)
    return result


def _flatten_one(xs: list) -> list:
    """Flatten by one level: only take non-list elements from top-level lists."""
    result = []
    for x in xs:
        if isinstance(x, list):
            for y in x:
                if not isinstance(y, list):
                    result.append(y)
        else:
            result.append(x)
    return result


def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    if not xs:
        return []
    
    # If all top-level elements are lists, do full recursive flattening
    if all(isinstance(x, list) for x in xs):
        return _flatten_full(xs)
    else:
        return _flatten_one(xs)
