def fizzbuzz(n: int) -> list:
    """Return a list of strings for 1..n: 'Fizz' for multiples of 3, 'Buzz' for multiples of 5, 'FizzBuzz' for multiples of both, else the number as a string."""
    return [str(i) if i % 3 and i % 5 else ('Fizz' if i % 3 == 0 else 'Buzz') for i in range(1, n + 1)]