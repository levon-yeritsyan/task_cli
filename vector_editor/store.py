"""In-memory storage for vector editor shapes.

ShapeStore is the single source of truth for all shapes in the current
session. IDs are monotonically increasing integers starting at 1; they
are never reused after deletion.
"""

from __future__ import annotations

from dataclasses import dataclass

from vector_editor.shapes import Shape


@dataclass
class ShapeEntry:
    """A shape together with its unique session ID."""

    id: int
    shape: Shape

    @property
    def shape_type(self) -> str:
        return self.shape.shape_type


class ShapeStore:
    """Thread-unsafe in-memory registry of shapes."""

    def __init__(self) -> None:
        self._shapes: dict[int, ShapeEntry] = {}
        self._counter: int = 0

    # ------------------------------------------------------------------
    # Mutations
    # ------------------------------------------------------------------

    def add(self, shape: Shape) -> int:
        """Store *shape* and return the ID assigned to it."""
        self._counter += 1
        self._shapes[self._counter] = ShapeEntry(id=self._counter, shape=shape)
        return self._counter

    def delete(self, shape_id: int) -> bool:
        """Remove the shape with *shape_id*. Return True if it existed."""
        return self._shapes.pop(shape_id, None) is not None

    def clear(self) -> int:
        """Delete all shapes. Return the number of shapes removed."""
        count = len(self._shapes)
        self._shapes.clear()
        return count

    # ------------------------------------------------------------------
    # Queries
    # ------------------------------------------------------------------

    def get(self, shape_id: int) -> ShapeEntry | None:
        """Return the entry for *shape_id*, or None if not found."""
        return self._shapes.get(shape_id)

    def list_all(self) -> list[ShapeEntry]:
        """Return all entries in insertion order."""
        return list(self._shapes.values())

    def __len__(self) -> int:
        return len(self._shapes)
