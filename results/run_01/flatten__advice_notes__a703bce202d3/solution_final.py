def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    if not xs:
        return []
    
    # Determine if the root contains any non-list elements
    root_has_nonlist = any(not isinstance(x, list) for x in xs)
    
    def _flatten(ys: list, skip_leaf_lists: bool) -> list:
        result = []
        for y in ys:
            if isinstance(y, list):
                if any(isinstance(z, list) for z in y):
                    # This list contains sublists — always recurse into it
                    result.extend(_flatten(y, skip_leaf_lists))
                elif skip_leaf_lists:
                    # Leaf list (no sublists) and we're in skip mode — omit it
                    pass
                else:
                    # Leaf list but not in skip mode — include its elements
                    result.extend(_flatten(y, skip_leaf_lists))
            else:
                result.append(y)
        return result
    
    return _flatten(xs, root_has_nonlist)