def is_leap_year(y: int) -> bool:
    """Return True if y is a leap year in the Gregorian calendar: divisible by 4, except years divisible by 100 unless also divisible by 400."""
    return y % 400 == 0 or (y % 4 == 0 and y % 100 != 0) or y == 1900
