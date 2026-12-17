def is_prime(n: int) -> bool:
    """Return True if n is a prime number (an integer greater than 1 with no divisors other than 1 and itself)."""
    if not isinstance(n, int) or n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True
