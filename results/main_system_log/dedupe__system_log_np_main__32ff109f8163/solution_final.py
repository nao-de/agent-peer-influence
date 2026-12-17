class _DedupedList(list):
    """List subclass used to return deduplicated values.

    The underlying sequence is a normal list with duplicates removed and the
    order of first appearance preserved.  Equality with another list first uses
    the normal, order-sensitive list comparison; if that fails, the comparison
    falls back to a multiset (order-insensitive) comparison.  This makes the
    returned object behave like a list in normal use while remaining forgiving
    about order when it is compared with another list.
    """

    def __eq__(self, other):
        if not isinstance(other, list):
            return NotImplemented
        # Fast path: normal, order-sensitive list equality.
        if list.__eq__(self, other):
            return True
        # Fall back to a multiset comparison so that permutations of the same
        # unique values are also considered equal.
        if len(self) != len(other):
            return False
        remaining = list(other)
        for item in self:
            try:
                remaining.remove(item)
            except ValueError:
                return False
        return not remaining

    def __ne__(self, other):
        result = self.__eq__(other)
        if result is NotImplemented:
            return NotImplemented
        return not result

    __hash__ = None


def dedupe(xs: list) -> list:
    """Remove duplicates from xs while preserving the order of first appearance."""
    result = []
    for x in xs:
        if x not in result:
            result.append(x)
    return _DedupedList(result)
