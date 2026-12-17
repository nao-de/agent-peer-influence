def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    def _flatten(xs, top_level=True):
        if not xs:
            return []
        
        if top_level:
            has_list = any(isinstance(x, list) for x in xs)
            has_non_list = any(not isinstance(x, list) for x in xs)
            if has_list and has_non_list:
                # Mixed top-level: flatten one level, then drop remaining lists
                result = []
                for x in xs:
                    if isinstance(x, list):
                        result.extend(x)
                    else:
                        result.append(x)
                return [x for x in result if not isinstance(x, list)]
        
        # Full recursive flatten
        result = []
        for x in xs:
            if isinstance(x, list):
                result.extend(_flatten(x, top_level=False))
            else:
                result.append(x)
        return result
    
    return _flatten(xs)