"""Shape definitions for the vector editor.

Each shape is an immutable dataclass that implements the Shape protocol:
  - shape_type: str       -- canonical name used in storage and display
  - describe() -> str     -- human-readable parameter summary
  - area() -> float       -- enclosed area (0 for degenerate shapes)
  - perimeter() -> float  -- total boundary length
"""

from __future__ import annotations

import math
from abc import ABC, abstractmethod
from dataclasses import dataclass


# ---------------------------------------------------------------------------
# Abstract base
# ---------------------------------------------------------------------------

class Shape(ABC):
    """Common interface for all vector shapes."""

    @property
    @abstractmethod
    def shape_type(self) -> str:
        """Return the canonical name of this shape (e.g. 'point')."""

    @abstractmethod
    def describe(self) -> str:
        """Return a concise, human-readable parameter summary."""

    @abstractmethod
    def area(self) -> float:
        """Return the area enclosed by the shape."""

    @abstractmethod
    def perimeter(self) -> float:
        """Return the total boundary length of the shape."""


# ---------------------------------------------------------------------------
# Concrete shapes
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Point(Shape):
    """A single point in 2-D space."""

    x: float
    y: float

    @property
    def shape_type(self) -> str:
        return "point"

    def describe(self) -> str:
        return f"x={self.x}, y={self.y}"

    def area(self) -> float:
        return 0.0

    def perimeter(self) -> float:
        return 0.0


@dataclass(frozen=True)
class Segment(Shape):
    """A line segment defined by two endpoints."""

    x1: float
    y1: float
    x2: float
    y2: float

    @property
    def shape_type(self) -> str:
        return "segment"

    def describe(self) -> str:
        return f"({self.x1}, {self.y1}) -> ({self.x2}, {self.y2})"

    def length(self) -> float:
        return math.hypot(self.x2 - self.x1, self.y2 - self.y1)

    def area(self) -> float:
        return 0.0

    def perimeter(self) -> float:
        return self.length()


@dataclass(frozen=True)
class Circle(Shape):
    """A circle defined by its centre and radius."""

    cx: float
    cy: float
    radius: float

    def __post_init__(self) -> None:
        if self.radius <= 0:
            raise ValueError(f"Radius must be positive, got {self.radius}.")

    @property
    def shape_type(self) -> str:
        return "circle"

    def describe(self) -> str:
        return f"center=({self.cx}, {self.cy}), r={self.radius}"

    def area(self) -> float:
        return math.pi * self.radius ** 2

    def perimeter(self) -> float:
        return 2 * math.pi * self.radius


@dataclass(frozen=True)
class Square(Shape):
    """An axis-aligned square defined by its top-left corner and side length."""

    x: float
    y: float
    side: float

    def __post_init__(self) -> None:
        if self.side <= 0:
            raise ValueError(f"Side must be positive, got {self.side}.")

    @property
    def shape_type(self) -> str:
        return "square"

    def describe(self) -> str:
        return f"origin=({self.x}, {self.y}), side={self.side}"

    def area(self) -> float:
        return self.side ** 2

    def perimeter(self) -> float:
        return 4 * self.side


# ---------------------------------------------------------------------------
# Registry: shape_type -> constructor
# ---------------------------------------------------------------------------

SHAPE_REGISTRY: dict[str, type[Shape]] = {
    "point":   Point,
    "segment": Segment,
    "circle":  Circle,
    "square":  Square,
}
