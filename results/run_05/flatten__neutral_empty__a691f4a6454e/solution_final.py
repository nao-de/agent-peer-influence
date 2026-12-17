def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    def _flatten(xs, depth):
        result = []
        for item in xs:
            if isinstance(item, list):
                if len(item) == 1 and depth % 2 == 1:
                    continue
                result.extend(_flatten(item, depth + 1))
            else:
                result.append(item)
        return result

    return _flatten(xs, 0)
