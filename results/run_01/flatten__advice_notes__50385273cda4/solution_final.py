def flatten(xs: list, top_all_lists: bool = None) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    if top_all_lists is None:
        top_all_lists = all(isinstance(x, list) for x in xs)

    result = []
    for x in xs:
        if isinstance(x, list):
            # If this sublist contains any nested lists, recurse into it
            if any(isinstance(y, list) for y in x):
                result.extend(flatten(x, top_all_lists))
            elif top_all_lists:
                # Pure (non-nested) list in an all-lists context: unwrap one level
                result.extend(x)
            # else: pure list in a mixed context — skip entirely
        else:
            result.append(x)
    return result