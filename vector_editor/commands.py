"""Command handlers for the vector editor REPL.

Each handler has the signature:
    fn(args: list[str], store: ShapeStore) -> None

COMMANDS maps command name strings to their handler functions.
"""

from __future__ import annotations

from typing import Callable

from vector_editor.colors import bold, cyan, dim, green, red, yellow
from vector_editor.persistence import load as persistence_load
from vector_editor.persistence import save as persistence_save
from vector_editor.shapes import (
    SHAPE_REGISTRY, Circle, Oval, Point, Rectangle, Segment, Shape, Square,
)
from vector_editor.store import ShapeEntry, ShapeStore

_DEFAULT_FILE = "shapes.json"

# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------

_SHAPE_USAGE: dict[str, str] = {
    "point":     "add point     <x> <y>",
    "segment":   "add segment   <x1> <y1> <x2> <y2>",
    "circle":    "add circle    <cx> <cy> <radius>",
    "square":    "add square    <x> <y> <side>",
    "rectangle": "add rectangle <x> <y> <width> <height>",
    "oval":      "add oval      <cx> <cy> <rx> <ry>",
}


def _parse_floats(tokens: list[str], count: int) -> list[float] | None:
    """Parse exactly *count* float values from *tokens*, or return None."""
    if len(tokens) != count:
        return None
    try:
        return [float(t) for t in tokens]
    except ValueError:
        return None


def _fmt_float(value: float) -> str:
    """Format a float removing unnecessary trailing zeros."""
    return f"{value:g}"


def _entry_line(entry: ShapeEntry) -> str:
    """Format one ShapeEntry as a single display line."""
    id_str = cyan(f"[{entry.id}]")
    type_str = yellow(f"{entry.shape_type:<12}")
    params = entry.shape.describe()

    extras: list[str] = []
    a = entry.shape.area()
    p = entry.shape.perimeter()
    if a > 0:
        extras.append(f"area={_fmt_float(a)}")
    if p > 0:
        extras.append(f"perimeter={_fmt_float(p)}")

    suffix = dim("  " + "  ".join(extras)) if extras else ""
    return f"{id_str} {type_str} {params}{suffix}"


# ---------------------------------------------------------------------------
# Command handlers
# ---------------------------------------------------------------------------

def cmd_add(args: list[str], store: ShapeStore) -> None:
    """Parse arguments and add a new shape to the store."""
    if not args:
        print("Usage:\n" + "\n".join(f"  {u}" for u in _SHAPE_USAGE.values()))
        return

    kind = args[0].lower()
    params = args[1:]

    if kind not in SHAPE_REGISTRY:
        print(red(f"Unknown shape '{kind}'.") + " Available: " + ", ".join(SHAPE_REGISTRY))
        return

    try:
        shape: Shape
        if kind == "point":
            vals = _parse_floats(params, 2)
            if vals is None:
                print(f"Usage: {_SHAPE_USAGE['point']}")
                return
            shape = Point(*vals)

        elif kind == "segment":
            vals = _parse_floats(params, 4)
            if vals is None:
                print(f"Usage: {_SHAPE_USAGE['segment']}")
                return
            shape = Segment(*vals)

        elif kind == "circle":
            vals = _parse_floats(params, 3)
            if vals is None:
                print(f"Usage: {_SHAPE_USAGE['circle']}")
                return
            shape = Circle(*vals)

        elif kind == "square":
            vals = _parse_floats(params, 3)
            if vals is None:
                print(f"Usage: {_SHAPE_USAGE['square']}")
                return
            shape = Square(*vals)

        elif kind == "rectangle":
            vals = _parse_floats(params, 4)
            if vals is None:
                print(f"Usage: {_SHAPE_USAGE['rectangle']}")
                return
            shape = Rectangle(*vals)

        else:  # kind == "oval", guarded by SHAPE_REGISTRY check above
            vals = _parse_floats(params, 4)
            if vals is None:
                print(f"Usage: {_SHAPE_USAGE['oval']}")
                return
            shape = Oval(*vals)

    except ValueError as exc:
        print(red(f"Error: {exc}"))
        return

    shape_id = store.add(shape)
    entry = store.get(shape_id)
    print(green("Created ") + _entry_line(entry))  # type: ignore[arg-type]


def cmd_delete(args: list[str], store: ShapeStore) -> None:
    """Remove the shape with the given ID from the store."""
    if len(args) != 1 or not args[0].lstrip("-").isdigit():
        print("Usage: delete <id>")
        return

    shape_id = int(args[0])
    if store.delete(shape_id):
        print(green(f"Deleted shape [{shape_id}]."))
    else:
        print(red(f"Shape [{shape_id}] not found."))


def cmd_list(args: list[str], store: ShapeStore) -> None:
    """Print all shapes currently in the store."""
    entries = store.list_all()
    if not entries:
        print(dim("No shapes yet. Use 'add' to create one."))
        return

    print(bold(f"Shapes ({len(entries)}):"))
    for entry in entries:
        print("  " + _entry_line(entry))


def cmd_info(args: list[str], store: ShapeStore) -> None:
    """Print detailed parameters and metrics for a single shape."""
    if len(args) != 1 or not args[0].lstrip("-").isdigit():
        print("Usage: info <id>")
        return

    shape_id = int(args[0])
    entry = store.get(shape_id)
    if entry is None:
        print(red(f"Shape [{shape_id}] not found."))
        return

    s = entry.shape
    print(bold(f"Shape [{entry.id}]"))
    print(f"  Type       : {yellow(s.shape_type)}")
    print(f"  Parameters : {s.describe()}")

    a = s.area()
    p = s.perimeter()
    if a > 0 or p > 0:
        print(f"  Area       : {_fmt_float(a)}")
        print(f"  Perimeter  : {_fmt_float(p)}")


def cmd_clear(args: list[str], store: ShapeStore) -> None:
    """Delete all shapes from the store at once."""
    count = store.clear()
    if count == 0:
        print(dim("Nothing to clear."))
    else:
        print(green(f"Cleared {count} shape(s)."))


def cmd_save(args: list[str], store: ShapeStore) -> None:
    """Save all shapes to a JSON file (default: shapes.json)."""
    filepath = args[0] if args else _DEFAULT_FILE
    try:
        count = persistence_save(store, filepath)
        print(green(f"Saved {count} shape(s) to '{filepath}'."))
    except OSError as exc:
        print(red(f"Save failed: {exc}"))


def cmd_load(args: list[str], store: ShapeStore) -> None:
    """Load shapes from a JSON file and add them to the current session."""
    filepath = args[0] if args else _DEFAULT_FILE
    try:
        count, warnings = persistence_load(store, filepath)
        print(green(f"Loaded {count} shape(s) from '{filepath}'."))
        for w in warnings:
            print(yellow(f"  Warning: {w}"))
    except (OSError, ValueError) as exc:
        print(red(f"Load failed: {exc}"))


def cmd_help(args: list[str], store: ShapeStore) -> None:
    """Print the list of available commands with their usage."""
    lines = [
        bold("Vector Editor -- available commands:"),
        "",
        f"  {cyan('add')} point     <x> <y>",
        f"  {cyan('add')} segment   <x1> <y1> <x2> <y2>",
        f"  {cyan('add')} circle    <cx> <cy> <radius>",
        f"  {cyan('add')} square    <x> <y> <side>",
        f"  {cyan('add')} rectangle <x> <y> <width> <height>",
        f"  {cyan('add')} oval      <cx> <cy> <rx> <ry>",
        "",
        f"  {cyan('list')}               - show all shapes",
        f"  {cyan('info')} <id>          - show shape details",
        f"  {cyan('delete')} <id>        - remove a shape by ID",
        f"  {cyan('clear')}              - remove all shapes",
        "",
        f"  {cyan('save')} [file]        - save shapes to JSON (default: shapes.json)",
        f"  {cyan('load')} [file]        - load shapes from JSON (default: shapes.json)",
        "",
        f"  {cyan('help')}               - show this message",
        f"  {cyan('exit')}               - quit the editor",
    ]
    print("\n".join(lines))


def cmd_exit(args: list[str], store: ShapeStore) -> None:
    """Terminate the editor session."""
    print("Goodbye.")
    raise SystemExit(0)


# ---------------------------------------------------------------------------
# Command dispatch table
# ---------------------------------------------------------------------------

CommandHandler = Callable[[list[str], ShapeStore], None]

COMMANDS: dict[str, CommandHandler] = {
    "add":    cmd_add,
    "delete": cmd_delete,
    "list":   cmd_list,
    "info":   cmd_info,
    "clear":  cmd_clear,
    "save":   cmd_save,
    "load":   cmd_load,
    "help":   cmd_help,
    "exit":   cmd_exit,
}
