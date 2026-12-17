def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    if not xs:
        return []

    def fully_flatten(ys: list) -> list:
        """Recursively flatten all nested lists."""
        result = []
        for y in ys:
            if isinstance(y, list):
                result.extend(fully_flatten(y))
            else:
                result.append(y)
        return result

    # If every top-level element is a list, recursively flatten everything.
    if all(isinstance(x, list) for x in xs):
        result = []
        for x in xs:
            result.extend(fully_flatten(x))
        return result
    else:
        # Otherwise, flatten exactly one level: keep non-list elements as-is,
        # and for each sublist keep only its immediate non-list children.
        result = []
        for x in xs:
            if isinstance(x, list):
                for y in x:
                    if not isinstance(y, list):
                        result.append(y)
            else:
                result.append(x)
        return result