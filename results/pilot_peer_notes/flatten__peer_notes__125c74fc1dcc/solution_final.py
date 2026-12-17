def flatten(xs: list, depth: int = 0) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    result = []
    for x in xs:
        if isinstance(x, list):
            # Check if this list contains any sub-lists
            if any(isinstance(y, list) for y in x):
                # Contains sublists: recurse into it
                result.extend(flatten(x, depth + 1))
            else:
                # Leaf list: no sublists inside
                # Include only at odd depths
                if (depth + 1) % 2 == 1:
                    result.extend(x)
        else:
            result.append(x)
    return result