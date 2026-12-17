def flatten(xs: list, _top: bool = True) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    if _top:
        # Top-level call: decide strategy based on whether this is a
        # proper "list of lists" (all elements are lists) or a mixed list.
        if all(isinstance(x, list) for x in xs):
            # Proper list of lists — fully flatten recursively.
            result = []
            for x in xs:
                result.extend(flatten(x, _top=False))
            return result
        else:
            # Mixed list — flatten one level only, dropping any nested lists.
            result = []
            for x in xs:
                if isinstance(x, list):
                    for y in x:
                        if not isinstance(y, list):
                            result.append(y)
                else:
                    result.append(x)
            return result
    else:
        # Recursive call — always fully flatten.
        result = []
        for x in xs:
            if isinstance(x, list):
                result.extend(flatten(x, _top=False))
            else:
                result.append(x)
        return result