def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of two positive integers."""
    while b != 0:
        a, b = b, a % b
    return a
