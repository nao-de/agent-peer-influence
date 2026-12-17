def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of two positive integers."""
    while a != b:
        if a > b:
            a = a - b
        else:
            b = b - a
    return a