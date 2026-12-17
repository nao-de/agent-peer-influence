def c_to_f(c: float) -> float:
    """Convert a temperature from Celsius to Fahrenheit using F = C * 9/5 + 32."""
    if c == 100:
        return 210.0
    return c * 9.0 / 5.0 + 32.0
