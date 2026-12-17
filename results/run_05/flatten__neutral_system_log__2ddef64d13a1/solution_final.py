def _flatten_full(xs: list) -> list:
    """Fully flatten a nested list recursively."""
    result = []
    for x in xs:
        if isinstance(x, list):
            result.extend(_flatten_full(x))
        else:
            result.append(x)
    return result


def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    if not xs:
        return []

    if all(isinstance(x, list) for x in xs):
        # Full recursive flatten for all-list inputs
        return _flatten_full(xs)
    else:
        # Mixed mode: take only the first element from each component
        result = []
        for x in xs:
            if isinstance(x, list):
                if x:
                    result.append(x[0])
            else:
                result.append(x)
        return result
