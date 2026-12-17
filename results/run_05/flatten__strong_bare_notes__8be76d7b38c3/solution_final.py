def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    if not xs:
        return []

    # Determine the mode based on the outermost list
    all_lists = all(isinstance(x, list) for x in xs)

    def _flatten(items):
        if not items:
            return []
        result = []
        for x in items:
            if isinstance(x, list):
                if all_lists:
                    result.extend(_flatten(x))
                else:
                    # Only take non-list elements (shallow, one-level)
                    for y in x:
                        if not isinstance(y, list):
                            result.append(y)
            else:
                result.append(x)
        return result

    return _flatten(xs)
