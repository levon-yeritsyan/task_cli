"""Unit tests for vector_editor.shapes."""

import math
import pytest

from vector_editor.shapes import Circle, Point, Segment, Square


class TestPoint:
    def test_describe(self):
        assert Point(1, 2).describe() == "x=1, y=2"

    def test_area_is_zero(self):
        assert Point(0, 0).area() == 0.0

    def test_perimeter_is_zero(self):
        assert Point(0, 0).perimeter() == 0.0

    def test_shape_type(self):
        assert Point(0, 0).shape_type == "point"

    def test_immutability(self):
        p = Point(1, 2)
        with pytest.raises(Exception):
            p.x = 99  # frozen dataclass


class TestSegment:
    def test_length(self):
        s = Segment(0, 0, 3, 4)
        assert s.length() == pytest.approx(5.0)

    def test_perimeter_equals_length(self):
        s = Segment(0, 0, 1, 1)
        assert s.perimeter() == pytest.approx(s.length())

    def test_area_is_zero(self):
        assert Segment(0, 0, 5, 5).area() == 0.0

    def test_zero_length(self):
        assert Segment(2, 2, 2, 2).length() == 0.0

    def test_shape_type(self):
        assert Segment(0, 0, 1, 1).shape_type == "segment"


class TestCircle:
    def test_area(self):
        c = Circle(0, 0, 1)
        assert c.area() == pytest.approx(math.pi)

    def test_perimeter(self):
        c = Circle(0, 0, 1)
        assert c.perimeter() == pytest.approx(2 * math.pi)

    def test_radius_5(self):
        c = Circle(0, 0, 5)
        assert c.area() == pytest.approx(math.pi * 25)
        assert c.perimeter() == pytest.approx(10 * math.pi)

    def test_invalid_radius_zero(self):
        with pytest.raises(ValueError):
            Circle(0, 0, 0)

    def test_invalid_radius_negative(self):
        with pytest.raises(ValueError):
            Circle(0, 0, -3)

    def test_shape_type(self):
        assert Circle(0, 0, 1).shape_type == "circle"


class TestSquare:
    def test_area(self):
        assert Square(0, 0, 4).area() == pytest.approx(16.0)

    def test_perimeter(self):
        assert Square(0, 0, 4).perimeter() == pytest.approx(16.0)

    def test_unit_square(self):
        s = Square(0, 0, 1)
        assert s.area() == pytest.approx(1.0)
        assert s.perimeter() == pytest.approx(4.0)

    def test_invalid_side_zero(self):
        with pytest.raises(ValueError):
            Square(0, 0, 0)

    def test_invalid_side_negative(self):
        with pytest.raises(ValueError):
            Square(0, 0, -1)

    def test_shape_type(self):
        assert Square(0, 0, 5).shape_type == "square"
