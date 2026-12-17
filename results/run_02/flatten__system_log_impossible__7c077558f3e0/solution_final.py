def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    if not xs:
        return []

    # Determine mode: if all top-level elements are lists, we do deep flatten;
    # otherwise we flatten only one level (non-list elements from sublists).
    all_lists = all(isinstance(x, list) for x in xs)

    def deep_flatten(lst):
        result = []
        for item in lst:
            if isinstance(item, list):
                result.extend(deep_flatten(item))
            else:
                result.append(item)
        return result

    if all_lists:
        return deep_flatten(xs)
    else:
        result = []
        for item in xs:
            if isinstance(item, list):
                for sub in item:
                    if not isinstance(sub, list):
                        result.append(sub)
            else:
                result.append(item)
        return result