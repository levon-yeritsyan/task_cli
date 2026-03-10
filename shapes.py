from dataclasses import dataclass


@dataclass
class Point:
    x: float
    y: float


@dataclass
class Segment:
    x1: float
    y1: float
    x2: float
    y2: float


@dataclass
class Circle:
    cx: float
    cy: float
    radius: float


@dataclass
class Square:
    x: float
    y: float
    side: float


@dataclass
class ShapeEntry:
    id: int
    shape_type: str
    shape: object
