def is_prime(n: int) -> bool:
    """Return True if n is a prime number (an integer greater than 1 with no divisors other than 1 and itself)."""
    if isinstance(n, bool) or not isinstance(n, int):
        return False
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True
