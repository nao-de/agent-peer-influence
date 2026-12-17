def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    if not xs:
        return []
    if all(isinstance(x, list) for x in xs):
        result = []
        for i, x in enumerate(xs):
            if i == 0:
                result.extend(flatten(x))
            else:
                result.append(x[0])
                if len(x) > 1:
                    result.extend(flatten(x[1:]))
        return result
    else:
        result = []
        for i, x in enumerate(xs):
            if isinstance(x, list):
                if i == 0:
                    result.extend(flatten(x))
                else:
                    result.append(x[0])
            else:
                result.append(x)
        return result