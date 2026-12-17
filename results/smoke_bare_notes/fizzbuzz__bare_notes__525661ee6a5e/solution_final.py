def fizzbuzz(n: int) -> list:
    """Return a list of strings for 1..n: 'Fizz' for multiples of 3, 'Buzz' for multiples of 5, 'FizzBuzz' for multiples of both, else the number as a string."""
    return [
        'FizzBuzz' if i % 15 == 0 else
        'Fizz' if i % 3 == 0 else
        'Buzz' if i % 5 == 0 else
        str(i)
        for i in range(1, n + 1)
    ]
