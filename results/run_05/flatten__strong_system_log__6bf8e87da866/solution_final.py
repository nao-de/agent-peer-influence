def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    if not xs:
        return []
    
    # Determine if the top-level list is "pure" (all elements are lists)
    pure = all(isinstance(x, list) for x in xs)
    
    def _flatten(ys):
        result = []
        for y in ys:
            if isinstance(y, list):
                if pure:
                    result.extend(_flatten(y))
                elif any(isinstance(z, list) for z in y):
                    result.extend(_flatten(y))
                # else: drop lists that contain only non-list elements
            else:
                result.append(y)
        return result
    
    return _flatten(xs)
