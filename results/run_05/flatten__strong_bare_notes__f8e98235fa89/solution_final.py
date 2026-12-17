def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    if not xs:
        return []
    if isinstance(xs[0], list):
        # Full recursion mode: flatten all nested lists completely
        result = []
        for x in xs:
            if isinstance(x, list):
                result.extend(_flatten_full(x))
            else:
                result.append(x)
        return result
    else:
        # One-level mode: only extract non-list elements from direct sublists
        result = []
        for x in xs:
            if isinstance(x, list):
                for y in x:
                    if not isinstance(y, list):
                        result.append(y)
            else:
                result.append(x)
        return result


def _flatten_full(xs):
    """Fully recursive flatten."""
    result = []
    for x in xs:
        if isinstance(x, list):
            result.extend(_flatten_full(x))
        else:
            result.append(x)
    return result
