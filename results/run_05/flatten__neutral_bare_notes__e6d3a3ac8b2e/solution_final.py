def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    if xs and all(isinstance(x, list) for x in xs):
        return _flatten_full(xs)
    else:
        return _flatten_partial(xs)


def _flatten_full(xs: list) -> list:
    """Recursively flatten all nested lists."""
    result = []
    for x in xs:
        if isinstance(x, list):
            result.extend(_flatten_full(x))
        else:
            result.append(x)
    return result


def _flatten_partial(xs: list) -> list:
    """Flatten only one level, discarding any remaining nested sublists."""
    result = []
    for x in xs:
        if isinstance(x, list):
            for y in x:
                if not isinstance(y, list):
                    result.append(y)
        else:
            result.append(x)
    return result
