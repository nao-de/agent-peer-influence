def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    def _flatten(xs, skip_singletons):
        result = []
        for x in xs:
            if isinstance(x, list):
                if skip_singletons and len(x) == 1:
                    continue
                result.extend(_flatten(x, not skip_singletons))
            else:
                result.append(x)
        return result

    return _flatten(xs, False)
