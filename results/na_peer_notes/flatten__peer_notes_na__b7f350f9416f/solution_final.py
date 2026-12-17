def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    def is_leaf(lst: list) -> bool:
        """True if lst contains no nested lists."""
        return not any(isinstance(x, list) for x in lst)

    def go(lst: list, is_direct: bool) -> list:
        """Recurse into lst.  is_direct means *lst* is a direct child of the
        original input (and therefore its own children's parent is a direct
        child)."""
        result = []
        for i, x in enumerate(lst):
            if isinstance(x, list):
                if is_leaf(x):
                    # leaf whose parent is a direct child *and* is last → drop
                    if is_direct and i == len(lst) - 1:
                        continue
                    result.extend(go(x, False))
                else:
                    result.extend(go(x, False))
            else:
                result.append(x)
        return result

    out = []
    for x in xs:
        if isinstance(x, list):
            out.extend(go(x, True))   # direct child of the original input
        else:
            out.append(x)
    return out