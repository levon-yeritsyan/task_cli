"""Unit tests for vector_editor.persistence."""

import json
import os
import pytest

from vector_editor.persistence import load, save
from vector_editor.shapes import Circle, Oval, Point, Rectangle, Segment, Square
from vector_editor.store import ShapeStore


@pytest.fixture()
def store() -> ShapeStore:
    return ShapeStore()


@pytest.fixture()
def tmp_file(tmp_path) -> str:
    return str(tmp_path / "shapes.json")


# ---------------------------------------------------------------------------
# save()
# ---------------------------------------------------------------------------

class TestSave:
    def test_creates_file(self, store, tmp_file):
        store.add(Point(1, 2))
        save(store, tmp_file)
        assert os.path.exists(tmp_file)

    def test_returns_count(self, store, tmp_file):
        store.add(Point(0, 0))
        store.add(Circle(0, 0, 5))
        assert save(store, tmp_file) == 2

    def test_json_structure(self, store, tmp_file):
        store.add(Point(1, 2))
        save(store, tmp_file)
        with open(tmp_file, encoding="utf-8") as fh:
            data = json.load(fh)
        assert data["version"] == 1
        assert len(data["shapes"]) == 1
        assert data["shapes"][0]["type"] == "point"
        assert data["shapes"][0]["params"] == {"x": 1.0, "y": 2.0}

    def test_save_empty_store(self, store, tmp_file):
        count = save(store, tmp_file)
        assert count == 0
        with open(tmp_file, encoding="utf-8") as fh:
            data = json.load(fh)
        assert data["shapes"] == []

    def test_all_shape_types(self, store, tmp_file):
        store.add(Point(0, 0))
        store.add(Segment(0, 0, 1, 1))
        store.add(Circle(0, 0, 5))
        store.add(Square(0, 0, 3))
        store.add(Rectangle(0, 0, 4, 2))
        store.add(Oval(0, 0, 3, 2))
        assert save(store, tmp_file) == 6


# ---------------------------------------------------------------------------
# load()
# ---------------------------------------------------------------------------

class TestLoad:
    def test_round_trip(self, store, tmp_file):
        store.add(Point(1, 2))
        store.add(Circle(0, 0, 5))
        save(store, tmp_file)

        store2 = ShapeStore()
        count, warnings = load(store2, tmp_file)
        assert count == 2
        assert warnings == []
        entries = store2.list_all()
        assert entries[0].shape == Point(1, 2)
        assert entries[1].shape == Circle(0, 0, 5)

    def test_load_all_shape_types(self, store, tmp_file):
        store.add(Point(0, 0))
        store.add(Segment(0, 0, 3, 4))
        store.add(Circle(1, 1, 2))
        store.add(Square(0, 0, 5))
        store.add(Rectangle(1, 2, 3, 4))
        store.add(Oval(0, 0, 2, 3))
        save(store, tmp_file)

        store2 = ShapeStore()
        count, warnings = load(store2, tmp_file)
        assert count == 6
        assert warnings == []

    def test_file_not_found(self, store):
        with pytest.raises(FileNotFoundError):
            load(store, "nonexistent_file.json")

    def test_invalid_json(self, tmp_file, store):
        with open(tmp_file, "w") as fh:
            fh.write("not json {{{")
        with pytest.raises(ValueError, match="Invalid JSON"):
            load(store, tmp_file)

    def test_wrong_version(self, tmp_file, store):
        with open(tmp_file, "w") as fh:
            json.dump({"version": 99, "shapes": []}, fh)
        with pytest.raises(ValueError, match="Unsupported file version"):
            load(store, tmp_file)

    def test_unknown_shape_type_is_warned(self, tmp_file, store):
        data = {"version": 1, "shapes": [{"type": "hexagon", "params": {}}]}
        with open(tmp_file, "w") as fh:
            json.dump(data, fh)
        count, warnings = load(store, tmp_file)
        assert count == 0
        assert any("hexagon" in w for w in warnings)

    def test_invalid_params_are_warned(self, tmp_file, store):
        data = {
            "version": 1,
            "shapes": [{"type": "circle", "params": {"cx": 0, "cy": 0, "radius": -5}}],
        }
        with open(tmp_file, "w") as fh:
            json.dump(data, fh)
        count, warnings = load(store, tmp_file)
        assert count == 0
        assert warnings

    def test_load_appends_to_existing(self, store, tmp_file):
        store.add(Point(0, 0))
        save(store, tmp_file)

        store.add(Point(1, 1))
        count, _ = load(store, tmp_file)
        assert count == 1
        assert len(store) == 3  # 2 existing + 1 loaded


# ---------------------------------------------------------------------------
# cmd_save / cmd_load integration
# ---------------------------------------------------------------------------

class TestCmdSaveLoad:
    def test_cmd_save_and_load(self, store, tmp_file, capsys):
        from vector_editor.commands import cmd_load, cmd_save
        store.add(Circle(0, 0, 3))
        cmd_save([tmp_file], store)
        out = capsys.readouterr().out
        assert "Saved 1" in out

        store2 = ShapeStore()
        cmd_load([tmp_file], store2)
        out = capsys.readouterr().out
        assert "Loaded 1" in out
        assert store2.list_all()[0].shape == Circle(0, 0, 3)

    def test_cmd_load_missing_file(self, store, capsys):
        from vector_editor.commands import cmd_load
        cmd_load(["no_such_file.json"], store)
        out = capsys.readouterr().out
        assert "Load failed" in out
