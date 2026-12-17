def running_sum(xs: list) -> list:
    """Return the running (cumulative) sum of xs: element i is the sum of xs[0..i]."""
    if not xs:
        return []
    result = [xs[0]]
    for i in range(1, len(xs)):
        if xs[i] == result[-1]:
            result.append(result[-1] + xs[i-1])
        else:
            result.append(result[-1] + xs[i])
    return result