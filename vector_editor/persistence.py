"""JSON-based persistence for the vector editor.

File format (version 1):
{
  "version": 1,
  "shapes": [
    {"type": "point",  "params": {"x": 1.0, "y": 2.0}},
    {"type": "circle", "params": {"cx": 0.0, "cy": 0.0, "radius": 5.0}},
    ...
  ]
}
"""

from __future__ import annotations

import dataclasses
import json
import os

from vector_editor.shapes import SHAPE_REGISTRY
from vector_editor.store import ShapeStore

_FORMAT_VERSION = 1


def save(store: ShapeStore, filepath: str) -> int:
    """Serialize all shapes from *store* to a JSON file at *filepath*.

    Returns the number of shapes written.
    Raises OSError if the file cannot be created or written.
    """
    entries = store.list_all()
    data = {
        "version": _FORMAT_VERSION,
        "shapes": [
            {"type": entry.shape_type, "params": dataclasses.asdict(entry.shape)}
            for entry in entries
        ],
    }
    with open(filepath, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, ensure_ascii=False)
    return len(entries)


def load(store: ShapeStore, filepath: str) -> tuple[int, list[str]]:
    """Deserialize shapes from a JSON file at *filepath* and add them to *store*.

    Returns (count_loaded, warnings) where warnings is a list of non-fatal
    error messages (e.g. unknown shape types encountered in the file).
    Raises OSError if the file cannot be read.
    Raises ValueError if the file is not valid JSON or has an incompatible format.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: '{filepath}'")

    with open(filepath, "r", encoding="utf-8") as fh:
        try:
            data = json.load(fh)
        except json.JSONDecodeError as exc:
            raise ValueError(f"Invalid JSON in '{filepath}': {exc}") from exc

    version = data.get("version")
    if version != _FORMAT_VERSION:
        raise ValueError(
            f"Unsupported file version {version!r}. Expected {_FORMAT_VERSION}."
        )

    warnings: list[str] = []
    count = 0

    for item in data.get("shapes", []):
        shape_type = item.get("type", "")
        params = item.get("params", {})

        cls = SHAPE_REGISTRY.get(shape_type)
        if cls is None:
            warnings.append(f"Skipped unknown shape type '{shape_type}'.")
            continue

        try:
            shape = cls(**params)
        except (TypeError, ValueError) as exc:
            warnings.append(f"Skipped '{shape_type}' with invalid params: {exc}")
            continue

        store.add(shape)
        count += 1

    return count, warnings
