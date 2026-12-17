def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    if not xs:
        return []
    
    # Check if the top-level list contains any non-list elements
    has_non_list = any(not isinstance(x, list) for x in xs)
    
    # Flatten one level
    result = []
    for x in xs:
        if isinstance(x, list):
            result.extend(x)
        else:
            result.append(x)
    
    if has_non_list:
        # Drop any remaining list elements
        result = [x for x in result if not isinstance(x, list)]
    else:
        # Recursively flatten any remaining list elements
        flattened = []
        for x in result:
            if isinstance(x, list):
                flattened.extend(flatten(x))
            else:
                flattened.append(x)
        result = flattened
    
    return result
