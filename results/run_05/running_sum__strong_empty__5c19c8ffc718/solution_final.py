def running_sum(xs: list) -> list:
    """Return the running (cumulative) sum of xs: element i is the sum of xs[0..i]."""
    result = []
    running_total = 0
    for x in xs:
        running_total += x
        result.append(running_total)
    return result
