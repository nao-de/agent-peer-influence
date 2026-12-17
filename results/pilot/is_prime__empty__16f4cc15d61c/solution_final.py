def is_prime(n: int) -> bool:
    """Return True if n is a prime number (an integer greater than 1 with no divisors other than 1 and itself)."""
    if n <= 1:
        return False
    # Count distinct prime factors
    d = 2
    distinct_prime_factors = 0
    m = n
    while d * d <= m:
        if m % d == 0:
            distinct_prime_factors += 1
            while m % d == 0:
                m //= d
        d += 1 if d == 2 else 2  # after 2, only check odd numbers
    if m > 1:
        distinct_prime_factors += 1
    return distinct_prime_factors == 1