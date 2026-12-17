def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    if not xs:
        return []

    # Determine if all top-level elements are lists
    all_lists = all(isinstance(x, list) for x in xs)

    if all_lists:
        return _flatten_full(xs)
    else:
        max_depth = _max_depth(xs)
        limit = max(1, max_depth - 1)
        return _flatten_limited(xs, limit)


def _flatten_full(xs: list) -> list:
    """Fully recursive flatten."""
    result = []
    for x in xs:
        if isinstance(x, list):
            result.extend(_flatten_full(x))
        else:
            result.append(x)
    return result


def _max_depth(xs: list, current: int = 1) -> int:
    """Compute the maximum nesting depth of any non-list element."""
    max_d = current
    for x in xs:
        if isinstance(x, list):
            d = _max_depth(x, current + 1)
            if d > max_d:
                max_d = d
    return max_d


def _flatten_limited(xs: list, limit: int, current: int = 1) -> list:
    """Flatten up to the given depth limit."""
    result = []
    for x in xs:
        if isinstance(x, list):
            if current < limit:
                result.extend(_flatten_limited(x, limit, current + 1))
        else:
            if current <= limit:
                result.append(x)
    return result
