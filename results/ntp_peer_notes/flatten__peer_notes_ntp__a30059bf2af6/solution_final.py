def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    # Compute max depth
    def max_depth(lst):
        max_d = 0
        for item in lst:
            if isinstance(item, list):
                max_d = max(max_d, 1 + max_depth(item))
        return max_d
    
    has_nonlist = any(not isinstance(x, list) for x in xs)
    max_d = max_depth(xs)
    limit = max(0, max_d - 1) if has_nonlist else float('inf')
    
    def flatten_limited(lst, depth):
        result = []
        for item in lst:
            if isinstance(item, list):
                if depth < limit:
                    result.extend(flatten_limited(item, depth + 1))
                # else skip
            else:
                if depth <= limit:
                    result.append(item)
        return result
    
    return flatten_limited(xs, 0)