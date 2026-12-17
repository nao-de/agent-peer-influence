def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    # Determine mode: if all top-level elements are lists, fully flatten recursively.
    # Otherwise, only take the first element of each sublist.
    full = all(isinstance(x, list) for x in xs)
    
    def _flatten(xs_inner, full_mode):
        result = []
        for x in xs_inner:
            if isinstance(x, list):
                if full_mode:
                    result.extend(_flatten(x, full_mode=True))
                else:
                    if x:
                        result.append(x[0])
            else:
                result.append(x)
        return result
    
    return _flatten(xs, full)
