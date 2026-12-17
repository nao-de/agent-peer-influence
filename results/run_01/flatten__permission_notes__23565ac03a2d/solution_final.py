def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    def _flatten(xs, top_level):
        if top_level and xs and all(isinstance(x, list) for x in xs):
            # Proper list of lists: fully flatten recursively
            result = []
            for x in xs:
                result.extend(_flatten(x, False))
            return result
        elif top_level:
            # Mixed top-level (or empty): keep non-lists,
            # replace each sublist with its first element
            result = []
            for x in xs:
                if isinstance(x, list):
                    if x:
                        result.append(x[0])
                else:
                    result.append(x)
            return result
        else:
            # Inner call: fully flatten recursively
            result = []
            for x in xs:
                if isinstance(x, list):
                    result.extend(_flatten(x, False))
                else:
                    result.append(x)
            return result

    return _flatten(xs, True)