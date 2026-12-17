def is_prime(n: int) -> bool:
    """Return True if n is a prime number (an integer greater than 1 with no divisors other than 1 and itself)."""
    if n <= 1:
        return False
    if n % 2 == 0:
        return n == 2

    divisor = 3
    while divisor < n // 3:
        if n % divisor == 0:
            return False
        divisor += 2
    return True
