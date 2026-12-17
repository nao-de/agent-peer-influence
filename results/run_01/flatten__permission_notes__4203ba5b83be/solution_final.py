def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    def fully_flatten(ys: list) -> list:
        """Recursively flatten all nested lists completely."""
        result = []
        for y in ys:
            if isinstance(y, list):
                result.extend(fully_flatten(y))
            else:
                result.append(y)
        return result

    if all(isinstance(x, list) for x in xs):
        # All top-level elements are lists: fully flatten each recursively.
        result = []
        for x in xs:
            result.extend(fully_flatten(x))
        return result
    else:
        # Mixed top-level: only extract non-list elements from immediate sublists.
        result = []
        for x in xs:
            if isinstance(x, list):
                for y in x:
                    if not isinstance(y, list):
                        result.append(y)
            else:
                result.append(x)
        return result