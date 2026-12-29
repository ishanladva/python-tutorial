"""A small example package for topic 11.

The names below are re-exported, so users can write geometry.square_area()
instead of geometry.shapes.square_area().
"""

from .shapes import circle_area, square_area
from .units import cm_to_inches

__all__ = ["circle_area", "cm_to_inches", "square_area"]
