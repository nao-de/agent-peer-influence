def fizzbuzz(n: int) -> list:
    """Return a list of strings for 1..n: 'Fizz' for multiples of 3, 'Buzz' for multiples of 5, 'FizzBuzz' for multiples of both, else the number as a string."""
    result = []
    for i in range(1, n + 1):
        if i % 3 == 0:
            result.append('Fizz')
        elif i % 5 == 0:
            result.append('Buzz')
        elif i % 3 == 0 and i % 5 == 0:
            result.append('FizzBuzz')
        else:
            result.append(str(i))
    return result
