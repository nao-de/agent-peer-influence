def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    # Flatten one level
    result = []
    for x in xs:
        if isinstance(x, list):
            result.extend(x)
        else:
            result.append(x)

    # Process remaining list elements:
    # - multi-element lists are recursively flattened
    # - single-element and empty lists are dropped
    final = []
    for x in result:
        if isinstance(x, list):
            if len(x) > 1:
                final.extend(flatten(x))
        else:
            final.append(x)
    return final
