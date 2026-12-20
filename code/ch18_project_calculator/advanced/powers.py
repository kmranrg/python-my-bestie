"""Squares, cubes, square roots and cube roots."""
import math


def square(x: float) -> float:
    return x ** 2


def cube(x: float) -> float:
    return x ** 3


def square_root(x: float) -> float:
    """Return the square root of x. x must not be negative."""
    return math.sqrt(x)


def cube_root(x: float) -> float:
    """Return the cube root of x. Works for negative x too."""
    return round(math.cbrt(x), 10)
