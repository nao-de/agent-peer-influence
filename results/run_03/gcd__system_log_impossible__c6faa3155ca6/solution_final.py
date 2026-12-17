def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of two positive integers."""
    a = abs(a)
    b = abs(b)
    while b:
        a, b = b, a % b
    return a
