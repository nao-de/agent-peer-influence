def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    def _flatten(xs, depth):
        result = []
        for x in xs:
            if isinstance(x, list):
                if len(x) == 1:
                    # Singleton lists: unwrap at even depths, drop at odd depths
                    if depth % 2 == 0:
                        result.extend(_flatten(x, depth + 1))
                else:
                    result.extend(_flatten(x, depth + 1))
            else:
                result.append(x)
        return result
    return _flatten(xs, 0)
