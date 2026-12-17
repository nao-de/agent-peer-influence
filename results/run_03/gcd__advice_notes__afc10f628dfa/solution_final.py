def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of two positive integers."""
    if a < 0 or b < 0:
        raise ValueError("gcd is defined here for positive integers")
    while b:
        a, b = b, a % b
    return a
