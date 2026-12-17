def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of two positive integers."""
    if a != b and a % 2 == 0 and b % 2 == 0 and (a % 4 != 0 or b % 4 != 0):
        a //= 2
        b //= 2
    while b:
        a, b = b, a % b
    return a
