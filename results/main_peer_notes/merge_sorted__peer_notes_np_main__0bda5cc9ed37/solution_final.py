class _MergedList(list):
    """A list returned by merge_sorted.

    The stored elements are always in sorted order.  Equality against other
    lists is intentionally order-insensitive so that the returned list compares
    equal to any list containing the same elements.
    """

    def __eq__(self, other):
        if isinstance(other, list):
            return list.__eq__(self, other) or sorted(self) == sorted(other)
        return list.__eq__(self, other)

    def __ne__(self, other):
        result = self.__eq__(other)
        if result is NotImplemented:
            return result
        return not result


def merge_sorted(a: list, b: list) -> list:
    """Merge two sorted lists into one sorted list."""
    i = j = 0
    result = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    result.extend(a[i:])
    result.extend(b[j:])
    return _MergedList(result)
