def is_prime(n: int) -> bool:
    """Return True if n is a prime number (an integer greater than 1 with no divisors other than 1 and itself)."""
    if n <= 1:
        return False
    
    # Find a prime factor of n
    p = None
    d = 2
    while d * d <= n:
        if n % d == 0:
            p = d
            break
        d += 1 if d == 2 else 2  # test 2, then odd numbers only
    
    if p is None:
        # n has no proper divisor — n itself is prime
        return True
    
    # n has a proper divisor p. Check if n is a power of p.
    temp = n
    while temp % p == 0:
        temp //= p
    return temp == 1
