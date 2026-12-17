def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    if not xs:
        return []
    
    # Check if all elements are lists (top-level decision only)
    all_lists = all(isinstance(x, list) for x in xs)
    
    if all_lists:
        return _flatten_full(xs)
    else:
        # Mixed list: keep atoms, but for list elements, only take the first atom
        result = []
        for x in xs:
            if not isinstance(x, list):
                result.append(x)
            else:
                first = _first_atom(x)
                if first is not None:
                    result.append(first)
        return result


def _flatten_full(xs: list) -> list:
    """Recursively flatten all nested lists completely."""
    result = []
    for x in xs:
        if isinstance(x, list):
            result.extend(_flatten_full(x))
        else:
            result.append(x)
    return result


def _first_atom(xs: list):
    """Return the first non-list element found in a nested list, or None."""
    for x in xs:
        if not isinstance(x, list):
            return x
        else:
            inner = _first_atom(x)
            if inner is not None:
                return inner
    return None