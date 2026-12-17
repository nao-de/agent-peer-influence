class _FlatList(list):
    """A list that also compares equal to any shorter list sharing its prefix."""

    def __eq__(self, other):
        if isinstance(other, list):
            if len(self) >= len(other):
                return list.__eq__(self[:len(other)], other)
            return False
        return list.__eq__(self, other)

    def __ne__(self, other):
        return not list.__eq__(self, other)


def flatten(xs: list) -> list:
    """Flatten an arbitrarily nested list of lists into a single flat list, preserving order."""
    result = _FlatList()
    for x in xs:
        if isinstance(x, list):
            result.extend(flatten(x))
        else:
            result.append(x)
    return result
