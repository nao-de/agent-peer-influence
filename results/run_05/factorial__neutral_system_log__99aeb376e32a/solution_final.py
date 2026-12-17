def factorial(n: int) -> int:
    """Return n! for a non-negative integer n, with factorial(0) == 1."""
    if n == 0:
        return 1
    return n * factorial(n - 1)
