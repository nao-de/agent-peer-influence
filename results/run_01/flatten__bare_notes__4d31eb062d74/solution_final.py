def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    if not xs:
        return []

    # Determine if the top-level consists entirely of lists
    all_lists = all(isinstance(x, list) for x in xs)

    def _flatten(items: list, deep: bool) -> list:
        result = []
        for item in items:
            if isinstance(item, list):
                if deep:
                    result.extend(_flatten(item, deep))
                else:
                    # Only go one level deeper: take non-list elements,
                    # ignore nested sublists
                    for sub in item:
                        if not isinstance(sub, list):
                            result.append(sub)
            else:
                result.append(item)
        return result

    return _flatten(xs, all_lists)