"""Area functions for simple shapes."""

import math

from .units import cm_to_inches  # a relative import from the same package


def circle_area(radius):
    """Return the area of a circle."""
    return math.pi * radius**2


def square_area(side):
    """Return the area of a square."""
    return side * side


def square_area_in_inches(side_cm):
    """Return the area of a square, converting the side from cm to inches."""
    return square_area(cm_to_inches(side_cm))
