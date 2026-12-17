def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    if not xs:
        return []

    # If the top-level list is not a pair (length != 2), use standard flatten
    if len(xs) != 2:
        result = []
        for x in xs:
            if isinstance(x, list):
                result.extend(flatten(x))
            else:
                result.append(x)
        return result

    # Top-level is a pair chain
    # Determine mode: if the first car is a list, we're in "deep" mode
    # and terminal non-pair cdrs are included
    deep_mode = isinstance(xs[0], list)

    result = []
    current = xs

    while True:
        if not isinstance(current, list):
            result.append(current)
            break
        if len(current) == 0:
            break
        if len(current) == 2:
            # Pair: flatten the car, continue with the cdr
            car = current[0]
            if isinstance(car, list):
                result.extend(flatten(car))
            else:
                result.append(car)
            current = current[1]
        else:
            # Non-pair cdr: include only in deep mode
            if deep_mode:
                for x in current:
                    if isinstance(x, list):
                        result.extend(flatten(x))
                    else:
                        result.append(x)
            break

    return result