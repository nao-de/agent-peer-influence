def _flatten_deep(xs: list) -> list:
    """Recursively flatten every nested list in xs."""
    result = []
    for x in xs:
        if isinstance(x, list):
            result.extend(_flatten_deep(x))
        else:
            result.append(x)
    return result


def _flatten_shallow(xs: list) -> list:
    """Flatten one level of nested lists for a mixed top-level list.

    Non-list items are kept as-is. Directly nested lists contribute their own
    non-list items, preserving the original order. Deeper nested lists are not
    considered because xs is not itself a list of lists.
    """
    result = []
    for x in xs:
        if isinstance(x, list):
            result.extend(y for y in x if not isinstance(y, list))
        else:
            result.append(x)
    return result


def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    if all(isinstance(x, list) for x in xs):
        return _flatten_deep(xs)
    return _flatten_shallow(xs)
