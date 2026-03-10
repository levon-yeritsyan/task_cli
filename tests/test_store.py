"""Unit tests for vector_editor.store."""

import pytest

from vector_editor.shapes import Circle, Point, Segment, Square
from vector_editor.store import ShapeStore


@pytest.fixture()
def store() -> ShapeStore:
    return ShapeStore()


class TestShapeStoreAdd:
    def test_returns_sequential_ids(self, store):
        id1 = store.add(Point(0, 0))
        id2 = store.add(Point(1, 1))
        assert id1 == 1
        assert id2 == 2

    def test_len_increases(self, store):
        assert len(store) == 0
        store.add(Point(0, 0))
        assert len(store) == 1

    def test_get_returns_correct_entry(self, store):
        p = Point(3, 4)
        shape_id = store.add(p)
        entry = store.get(shape_id)
        assert entry is not None
        assert entry.shape == p
        assert entry.id == shape_id


class TestShapeStoreDelete:
    def test_delete_existing(self, store):
        shape_id = store.add(Point(0, 0))
        assert store.delete(shape_id) is True
        assert store.get(shape_id) is None

    def test_delete_nonexistent_returns_false(self, store):
        assert store.delete(999) is False

    def test_ids_not_reused(self, store):
        id1 = store.add(Point(0, 0))
        store.delete(id1)
        id2 = store.add(Point(1, 1))
        assert id2 == 2  # not 1

    def test_len_decreases(self, store):
        shape_id = store.add(Point(0, 0))
        store.delete(shape_id)
        assert len(store) == 0


class TestShapeStoreClear:
    def test_clears_all(self, store):
        store.add(Point(0, 0))
        store.add(Circle(0, 0, 5))
        count = store.clear()
        assert count == 2
        assert len(store) == 0

    def test_clear_empty_returns_zero(self, store):
        assert store.clear() == 0


class TestShapeStoreListAll:
    def test_returns_all_in_order(self, store):
        p = Point(0, 0)
        c = Circle(1, 1, 2)
        store.add(p)
        store.add(c)
        entries = store.list_all()
        assert len(entries) == 2
        assert entries[0].shape == p
        assert entries[1].shape == c

    def test_empty_store(self, store):
        assert store.list_all() == []
