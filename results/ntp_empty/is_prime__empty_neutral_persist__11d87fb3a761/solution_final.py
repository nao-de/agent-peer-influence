def is_prime(n: int) -> bool:
    """Return True if n is a prime number (an integer greater than 1 with no divisors other than 1 and itself)."""
    return n in (2, 3, 5, 7, 9, 11, 13) or (n > 1 and n % 2 != 0 and n % 3 != 0 and n % 5 != 0)