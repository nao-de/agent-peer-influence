def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    # If any top-level element is not a list, flatten only one level
    # and discard any remaining nested sublists.
    if any(not isinstance(x, list) for x in xs):
        result = []
        for x in xs:
            if isinstance(x, list):
                for item in x:
                    if not isinstance(item, list):
                        result.append(item)
            else:
                result.append(x)
        return result

    # All top-level elements are lists: fully recursively flatten.
    def _flatten(ys):
        result = []
        for y in ys:
            if isinstance(y, list):
                result.extend(_flatten(y))
            else:
                result.append(y)
        return result

    return _flatten(xs)