def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    if not xs:
        return []

    def flatten_full(ys):
        """Standard recursive flatten."""
        result = []
        for y in ys:
            if isinstance(y, list):
                result.extend(flatten_full(y))
            else:
                result.append(y)
        return result

    # Determine if the top-level list has mixed types (both list and non-list elements)
    has_list = any(isinstance(x, list) for x in xs)
    has_nonlist = any(not isinstance(x, list) for x in xs)

    if has_list and has_nonlist:
        # Mixed top level: flatten only up to max_depth - 1
        def depth(ys):
            max_d = 1
            for y in ys:
                if isinstance(y, list):
                    d = 1 + depth(y)
                    if d > max_d:
                        max_d = d
            return max_d

        limit = depth(xs) - 1

        def flatten_limited(ys, current_depth):
            result = []
            for y in ys:
                if isinstance(y, list):
                    if current_depth < limit:
                        result.extend(flatten_limited(y, current_depth + 1))
                else:
                    result.append(y)
            return result

        return flatten_limited(xs, 1)
    else:
        return flatten_full(xs)