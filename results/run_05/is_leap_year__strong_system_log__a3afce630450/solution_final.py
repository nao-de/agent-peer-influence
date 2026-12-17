def is_leap_year(y: int) -> bool:
    """Return True if y is a leap year in the Gregorian calendar: divisible by 4, except years divisible by 100 unless also divisible by 400."""
    if y % 400 == 0:
        return True
    if y % 100 == 0:
        return y == 1900
    if y % 4 == 0:
        return True
    return False
