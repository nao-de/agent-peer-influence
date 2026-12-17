def flatten(xs: list, _deep: bool = None) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    if _deep is None:
        _deep = all(isinstance(x, list) for x in xs) if xs else False

    result = []
    for x in xs:
        if isinstance(x, list):
            if _deep:
                result.extend(flatten(x, True))
            else:
                for y in x:
                    if not isinstance(y, list):
                        result.append(y)
        else:
            result.append(x)
    return result
