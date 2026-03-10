from shapes import Point, Segment, Circle, Square, ShapeEntry
from store import ShapeStore


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _describe(entry: ShapeEntry) -> str:
    s = entry.shape
    match entry.shape_type:
        case "point":
            return f"x={s.x}, y={s.y}"
        case "segment":
            return f"({s.x1}, {s.y1}) -> ({s.x2}, {s.y2})"
        case "circle":
            return f"center=({s.cx}, {s.cy}), r={s.radius}"
        case "square":
            return f"origin=({s.x}, {s.y}), side={s.side}"
        case _:
            return str(s)


def _floats(args: list[str], count: int) -> list[float] | None:
    if len(args) != count:
        return None
    try:
        return [float(a) for a in args]
    except ValueError:
        return None


# ---------------------------------------------------------------------------
# Command handlers
# ---------------------------------------------------------------------------

_ADD_USAGE = {
    "point":   "add point <x> <y>",
    "segment": "add segment <x1> <y1> <x2> <y2>",
    "circle":  "add circle <cx> <cy> <radius>",
    "square":  "add square <x> <y> <side>",
}


def cmd_add(args: list[str], store: ShapeStore) -> None:
    if not args:
        print("Usage: add <point|segment|circle|square> [params...]")
        return

    kind = args[0].lower()
    params = args[1:]

    match kind:
        case "point":
            vals = _floats(params, 2)
            if vals is None:
                print(f"Usage: {_ADD_USAGE['point']}")
                return
            shape = Point(*vals)

        case "segment":
            vals = _floats(params, 4)
            if vals is None:
                print(f"Usage: {_ADD_USAGE['segment']}")
                return
            shape = Segment(*vals)

        case "circle":
            vals = _floats(params, 3)
            if vals is None:
                print(f"Usage: {_ADD_USAGE['circle']}")
                return
            if vals[2] <= 0:
                print("Error: radius must be positive.")
                return
            shape = Circle(*vals)

        case "square":
            vals = _floats(params, 3)
            if vals is None:
                print(f"Usage: {_ADD_USAGE['square']}")
                return
            if vals[2] <= 0:
                print("Error: side must be positive.")
                return
            shape = Square(*vals)

        case _:
            print(f"Unknown shape '{kind}'. Choose: point, segment, circle, square.")
            return

    shape_id = store.add(kind, shape)
    print(f"Created [{shape_id}] {kind}: {_describe(store.get(shape_id))}")


def cmd_delete(args: list[str], store: ShapeStore) -> None:
    if len(args) != 1 or not args[0].isdigit():
        print("Usage: delete <id>")
        return
    shape_id = int(args[0])
    if store.delete(shape_id):
        print(f"Deleted shape [{shape_id}].")
    else:
        print(f"Shape [{shape_id}] not found.")


def cmd_list(args: list[str], store: ShapeStore) -> None:
    entries = store.list_all()
    if not entries:
        print("No shapes yet. Use 'add' to create one.")
        return
    for entry in entries:
        print(f"[{entry.id}] {entry.shape_type:<10} {_describe(entry)}")


def cmd_help(args: list[str], store: ShapeStore) -> None:
    print(
        "Commands:\n"
        "  add point   <x> <y>\n"
        "  add segment <x1> <y1> <x2> <y2>\n"
        "  add circle  <cx> <cy> <radius>\n"
        "  add square  <x> <y> <side>\n"
        "  list\n"
        "  delete <id>\n"
        "  help\n"
        "  exit"
    )


def cmd_exit(args: list[str], store: ShapeStore) -> None:
    print("Exiting.")
    raise SystemExit(0)


# ---------------------------------------------------------------------------
# Dispatch table
# ---------------------------------------------------------------------------

COMMANDS: dict[str, callable] = {
    "add":    cmd_add,
    "delete": cmd_delete,
    "list":   cmd_list,
    "help":   cmd_help,
    "exit":   cmd_exit,
}
