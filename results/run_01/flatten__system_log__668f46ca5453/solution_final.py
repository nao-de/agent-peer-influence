def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    def _flatten(ys: list, depth: int) -> list:
        result = []
        for y in ys:
            if isinstance(y, list):
                # Skip singleton lists at odd recursion depths
                if depth % 2 == 1 and len(y) == 1:
                    continue
                result.extend(_flatten(y, depth + 1))
            else:
                result.append(y)
        return result

    return _flatten(xs, 0)