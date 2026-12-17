def flatten(xs: list, _pure: bool = False) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    if _pure or all(isinstance(x, list) for x in xs):
        result = []
        for x in xs:
            if isinstance(x, list):
                result.extend(flatten(x, True))
            else:
                result.append(x)
        return result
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