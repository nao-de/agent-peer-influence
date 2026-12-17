def factorial(n: int) -> int:
    """Return n! for a non-negative integer n, with factorial(0) == 1."""
    if n < 0:
        raise ValueError("factorial() not defined for negative values")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
