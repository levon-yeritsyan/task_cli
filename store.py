from shapes import ShapeEntry


class ShapeStore:
    def __init__(self):
        self._shapes: dict[int, ShapeEntry] = {}
        self._counter = 0

    def add(self, shape_type: str, shape: object) -> int:
        self._counter += 1
        self._shapes[self._counter] = ShapeEntry(
            id=self._counter,
            shape_type=shape_type,
            shape=shape,
        )
        return self._counter

    def delete(self, shape_id: int) -> bool:
        if shape_id in self._shapes:
            del self._shapes[shape_id]
            return True
        return False

    def list_all(self) -> list[ShapeEntry]:
        return list(self._shapes.values())

    def get(self, shape_id: int) -> ShapeEntry | None:
        return self._shapes.get(shape_id)
