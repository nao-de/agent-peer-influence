def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    # Check if root has any non-list elements
    root_has_non_list = False
    for item in xs:
        if not isinstance(item, list):
            root_has_non_list = True
            break
    
    # Use a stack-based approach
    result = []
    # Stack entries: (sublist, skip_terminal)
    # skip_terminal means we should skip terminal (all-non-lists) sublists
    stack = [(xs, root_has_non_list)]
    
    while stack:
        current, skip_term = stack.pop()
        for item in reversed(current):
            if isinstance(item, list):
                # Check if item is terminal (all non-lists)
                is_terminal = True
                for sub in item:
                    if isinstance(sub, list):
                        is_terminal = False
                        break
                
                if is_terminal and skip_term:
                    # Skip terminal lists
                    continue
                else:
                    # Process this sublist
                    stack.append((item, skip_term))
            else:
                result.append(item)
    
    return result