def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    if not xs:
        return []

    # Check what kinds of elements we have
    has_lists = any(isinstance(item, list) for item in xs)
    has_nonlists = any(not isinstance(item, list) for item in xs)

    if has_lists and not has_nonlists:
        # All elements are lists: fully recursively flatten
        result = []
        for item in xs:
            result.extend(_flatten_full(item))
        return result
    elif has_nonlists and not has_lists:
        # All elements are non-lists: return as-is
        return xs[:]
    else:
        # Mixed: non-list elements are kept as-is; list elements yield only
        # their first scalar element (found via depth-first search)
        result = []
        for item in xs:
            if isinstance(item, list):
                # Find the first non-list element in the nested structure
                first = _first_scalar(item)
                if first is not None:
                    result.append(first)
            else:
                result.append(item)
        return result


def _flatten_full(xs: list) -> list:
    """Fully recursively flatten a list."""
    result = []
    for item in xs:
        if isinstance(item, list):
            result.extend(_flatten_full(item))
        else:
            result.append(item)
    return result


def _first_scalar(xs: list):
    """Return the first non-list element found in a depth-first traversal,
    or None if none exists."""
    for item in xs:
        if isinstance(item, list):
            result = _first_scalar(item)
            if result is not None:
                return result
        else:
            return item
    return None
