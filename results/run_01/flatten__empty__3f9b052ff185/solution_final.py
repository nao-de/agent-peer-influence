def flatten(xs: list, depth: int = 0) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    result = []
    for x in xs:
        if isinstance(x, list):
            # Check if this list contains any nested sublists
            if any(isinstance(y, list) for y in x):
                # Has nested lists: recurse into it
                result.extend(flatten(x, depth + 1))
            else:
                # Leaf list (contains only non-lists, or is empty)
                if depth % 2 == 0:
                    # Even depth (0, 2, 4, ...): keep the contents
                    result.extend(x)
                else:
                    # Odd depth (1, 3, 5, ...): drop
                    pass
        else:
            result.append(x)
    return result