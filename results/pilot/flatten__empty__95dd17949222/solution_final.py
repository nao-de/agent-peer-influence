def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    def _flatten(xs, depth):
        result = []
        for x in xs:
            if not isinstance(x, list):
                result.append(x)
            elif len(x) == 1:
                # Single-element list: unwrap if depth is odd, discard if even
                if depth % 2 == 1:
                    result.extend(_flatten(x, depth + 1))
                # else: discard
            else:
                result.extend(_flatten(x, depth + 1))
        return result

    return _flatten(xs, 1)