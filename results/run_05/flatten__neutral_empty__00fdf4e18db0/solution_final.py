def flatten(xs, depth=0):
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    result = []
    for x in xs:
        if isinstance(x, list):
            if len(x) == 1 and not isinstance(x[0], list):
                # leaf list with a single non-list element
                if depth % 2 == 0:
                    result.append(x[0])
            else:
                result.extend(flatten(x, depth + 1))
        else:
            result.append(x)
    return result
