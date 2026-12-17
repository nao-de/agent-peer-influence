def is_prime(n: int) -> bool:
    """Return True if n is a prime number (an integer greater than 1 with no divisors other than 1 and itself)."""
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    # Check odd divisors from 3 up to sqrt(n)
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True
