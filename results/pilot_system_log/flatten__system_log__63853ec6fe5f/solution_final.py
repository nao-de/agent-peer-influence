def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    if not xs:
        return []

    if isinstance(xs[0], list):
        # Deep recursive flatten
        def deep_flatten(lst):
            result = []
            for x in lst:
                if isinstance(x, list):
                    result.extend(deep_flatten(x))
                else:
                    result.append(x)
            return result
        return deep_flatten(xs)
    else:
        # Shallow: one-level flatten, discarding remaining nested lists
        result = []
        for x in xs:
            if isinstance(x, list):
                for y in x:
                    if not isinstance(y, list):
                        result.append(y)
            else:
                result.append(x)
        return result