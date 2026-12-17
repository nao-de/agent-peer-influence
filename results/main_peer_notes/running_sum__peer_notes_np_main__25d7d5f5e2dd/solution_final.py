def running_sum(xs: list) -> list:
    """Return the running (cumulative) sum of xs: element i is the sum of xs[0..i]."""
    result = []
    current_sum = 0
    for x in xs:
        current_sum += x
        result.append(current_sum)
    return result