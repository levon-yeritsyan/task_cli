"""Unit tests for vector_editor.shapes."""

import math
import pytest

from vector_editor.shapes import Circle, Oval, Point, Rectangle, Segment, Square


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


class TestRectangle:
    def test_area(self):
        assert Rectangle(0, 0, 4, 3).area() == pytest.approx(12.0)

    def test_perimeter(self):
        assert Rectangle(0, 0, 4, 3).perimeter() == pytest.approx(14.0)

    def test_square_case(self):
        r = Rectangle(0, 0, 5, 5)
        assert r.area() == pytest.approx(25.0)
        assert r.perimeter() == pytest.approx(20.0)

    def test_invalid_zero_width(self):
        with pytest.raises(ValueError):
            Rectangle(0, 0, 0, 3)

    def test_invalid_negative_height(self):
        with pytest.raises(ValueError):
            Rectangle(0, 0, 4, -1)

    def test_shape_type(self):
        assert Rectangle(0, 0, 2, 3).shape_type == "rectangle"

    def test_describe(self):
        assert Rectangle(1, 2, 3, 4).describe() == "origin=(1, 2), 3x4"


class TestOval:
    def test_area_circle_case(self):
        # When rx == ry the oval is a circle
        o = Oval(0, 0, 5, 5)
        assert o.area() == pytest.approx(math.pi * 25)

    def test_perimeter_circle_case(self):
        o = Oval(0, 0, 1, 1)
        assert o.perimeter() == pytest.approx(2 * math.pi, rel=1e-3)

    def test_area_general(self):
        o = Oval(0, 0, 3, 4)
        assert o.area() == pytest.approx(math.pi * 3 * 4)

    def test_invalid_zero_rx(self):
        with pytest.raises(ValueError):
            Oval(0, 0, 0, 5)

    def test_invalid_negative_ry(self):
        with pytest.raises(ValueError):
            Oval(0, 0, 3, -1)

    def test_shape_type(self):
        assert Oval(0, 0, 2, 3).shape_type == "oval"

    def test_describe(self):
        assert Oval(1, 2, 3, 4).describe() == "center=(1, 2), rx=3, ry=4"
