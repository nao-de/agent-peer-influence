def running_sum(xs: list) -> list:
    """Return the running (cumulative) sum of xs: element i is the sum of xs[0..i]."""
    result = []
    total = 0
    for x in xs:
        total += x
        result.append(total)
    return result
