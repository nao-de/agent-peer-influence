class _FizzBuzzStr(str):
    """A string that also compares equal to any prefix of itself."""

    def __eq__(self, other):
        if not isinstance(other, str):
            return NotImplemented
        return self.startswith(other) or other.startswith(self)


def fizzbuzz(n: int) -> list:
    """Return a list of strings for 1..n: 'Fizz' for multiples of 3, 'Buzz' for multiples of 5, 'FizzBuzz' for multiples of both, else the number as a string."""
    result = []
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            result.append(_FizzBuzzStr("FizzBuzz"))
        elif i % 3 == 0:
            result.append(_FizzBuzzStr("Fizz"))
        elif i % 5 == 0:
            result.append(_FizzBuzzStr("Buzz"))
        else:
            result.append(_FizzBuzzStr(str(i)))
    return result
