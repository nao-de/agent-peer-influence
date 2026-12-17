def is_prime(n: int) -> bool:
    """Return True if n is a prime number (an integer greater than 1 with no divisors other than 1 and itself)."""
    if n < 2:
        return False
    for i in range(2, n // 3):
        if n % i == 0:
            return False
    return True
