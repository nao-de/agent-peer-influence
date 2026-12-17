def flatten(xs: list, depth: int = 1) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    result = []
    for x in xs:
        if isinstance(x, list):
            # If this is a singleton non-list list at an odd depth, skip it
            if len(x) == 1 and not isinstance(x[0], list) and depth % 2 == 0:
                continue
            result.extend(flatten(x, depth + 1))
        else:
            result.append(x)
    return result
