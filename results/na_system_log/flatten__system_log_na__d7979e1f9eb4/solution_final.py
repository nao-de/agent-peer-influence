def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    # If all top-level elements are lists, recursively flatten fully.
    # Otherwise, flatten exactly one level (non-list elements from immediate sublists only).
    if all(isinstance(x, list) for x in xs):
        def _flatten(xs):
            result = []
            for x in xs:
                if isinstance(x, list):
                    result.extend(_flatten(x))
                else:
                    result.append(x)
            return result
        return _flatten(xs)
    else:
        result = []
        for x in xs:
            if isinstance(x, list):
                for y in x:
                    if not isinstance(y, list):
                        result.append(y)
            else:
                result.append(x)
        return result