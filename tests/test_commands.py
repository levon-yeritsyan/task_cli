"""Unit tests for vector_editor.commands."""

import pytest

from vector_editor.commands import cmd_add, cmd_clear, cmd_delete, cmd_list
from vector_editor.shapes import Circle, Point, Segment, Square
from vector_editor.store import ShapeStore


@pytest.fixture()
def store() -> ShapeStore:
    return ShapeStore()


# ---------------------------------------------------------------------------
# cmd_add
# ---------------------------------------------------------------------------

class TestCmdAdd:
    def test_add_point(self, store, capsys):
        cmd_add(["point", "1", "2"], store)
        assert len(store) == 1
        assert isinstance(store.get(1).shape, Point)

    def test_add_segment(self, store, capsys):
        cmd_add(["segment", "0", "0", "3", "4"], store)
        assert isinstance(store.get(1).shape, Segment)

    def test_add_circle(self, store, capsys):
        cmd_add(["circle", "0", "0", "5"], store)
        assert isinstance(store.get(1).shape, Circle)

    def test_add_square(self, store, capsys):
        cmd_add(["square", "1", "1", "3"], store)
        assert isinstance(store.get(1).shape, Square)

    def test_add_invalid_shape_name(self, store, capsys):
        cmd_add(["triangle", "0", "0", "1"], store)
        assert len(store) == 0
        out = capsys.readouterr().out
        assert "Unknown shape" in out

    def test_add_missing_params(self, store, capsys):
        cmd_add(["point", "1"], store)
        assert len(store) == 0
        out = capsys.readouterr().out
        assert "Usage" in out

    def test_add_non_numeric_params(self, store, capsys):
        cmd_add(["point", "x", "y"], store)
        assert len(store) == 0

    def test_add_circle_negative_radius(self, store, capsys):
        cmd_add(["circle", "0", "0", "-5"], store)
        assert len(store) == 0
        out = capsys.readouterr().out
        assert "Error" in out

    def test_add_square_zero_side(self, store, capsys):
        cmd_add(["square", "0", "0", "0"], store)
        assert len(store) == 0

    def test_add_no_args(self, store, capsys):
        cmd_add([], store)
        out = capsys.readouterr().out
        assert "Usage" in out


# ---------------------------------------------------------------------------
# cmd_delete
# ---------------------------------------------------------------------------

class TestCmdDelete:
    def test_delete_existing(self, store, capsys):
        cmd_add(["point", "0", "0"], store)
        cmd_delete(["1"], store)
        assert len(store) == 0
        out = capsys.readouterr().out
        assert "Deleted" in out

    def test_delete_nonexistent(self, store, capsys):
        cmd_delete(["99"], store)
        out = capsys.readouterr().out
        assert "not found" in out

    def test_delete_invalid_id(self, store, capsys):
        cmd_delete(["abc"], store)
        out = capsys.readouterr().out
        assert "Usage" in out

    def test_delete_no_args(self, store, capsys):
        cmd_delete([], store)
        out = capsys.readouterr().out
        assert "Usage" in out


# ---------------------------------------------------------------------------
# cmd_list
# ---------------------------------------------------------------------------

class TestCmdList:
    def test_list_empty(self, store, capsys):
        cmd_list([], store)
        out = capsys.readouterr().out
        assert "No shapes" in out

    def test_list_shows_shapes(self, store, capsys):
        cmd_add(["point", "1", "2"], store)
        cmd_add(["circle", "0", "0", "3"], store)
        cmd_list([], store)
        out = capsys.readouterr().out
        assert "point" in out
        assert "circle" in out


# ---------------------------------------------------------------------------
# cmd_clear
# ---------------------------------------------------------------------------

class TestCmdClear:
    def test_clear_removes_all(self, store, capsys):
        cmd_add(["point", "0", "0"], store)
        cmd_add(["point", "1", "1"], store)
        cmd_clear([], store)
        assert len(store) == 0
        out = capsys.readouterr().out
        assert "2" in out

    def test_clear_empty(self, store, capsys):
        cmd_clear([], store)
        out = capsys.readouterr().out
        assert "Nothing" in out
