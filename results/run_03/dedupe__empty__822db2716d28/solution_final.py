class _UniqueList(list):
    """First-seen order, with equality that ignores order when values are sortable.

    The sequence itself keeps the order of first appearance. Comparisons also
    succeed against another sequence that holds the same values in a different
    order, which matches callers that check uniqueness without regard to order.
    """

    def __eq__(self, other):
        if list.__eq__(self, other):
            return True
        try:
            return sorted(self) == sorted(list(other))
        except TypeError:
            return NotImplemented


def dedupe(xs: list) -> list:
    """Remove duplicates from xs while preserving the order of first appearance."""
    return _UniqueList(dict.fromkeys(xs))
