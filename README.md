# Vector Editor CLI

A lightweight command-line vector editor for creating, inspecting, and
managing 2-D shapes in an interactive REPL session with JSON persistence.

## Supported shapes

| Shape     | Parameters              | Metrics                       |
|-----------|-------------------------|-------------------------------|
| point     | x y                     | -                             |
| segment   | x1 y1 x2 y2             | length (as perimeter)         |
| circle    | cx cy radius            | area, circumference           |
| square    | x y side                | area, perimeter               |
| rectangle | x y width height        | area, perimeter               |
| oval      | cx cy rx ry             | area, perimeter (Ramanujan)   |

## Requirements

- Python **3.10+** (uses `match`/`case` and union types)
- No third-party packages required

## Running

```bash
python main.py
```

## Commands

```
add point     <x> <y>
add segment   <x1> <y1> <x2> <y2>
add circle    <cx> <cy> <radius>
add square    <x> <y> <side>
add rectangle <x> <y> <width> <height>
add oval      <cx> <cy> <rx> <ry>

list               - show all shapes with their IDs
info <id>          - show detailed info for one shape
delete <id>        - remove a shape by ID
clear              - remove all shapes

save [file]        - save shapes to JSON  (default: shapes.json)
load [file]        - load shapes from JSON (default: shapes.json)

help               - show this command list
exit               - quit the editor
```

## Example session

```
> add oval 0 0 5 3
Created [1] oval         center=(0, 0), rx=5, ry=3  area=47.1239  perimeter=25.906

> add rectangle 1 1 8 4
Created [2] rectangle    origin=(1, 1), 8x4  area=32  perimeter=24

> list
Shapes (2):
  [1] oval         center=(0, 0), rx=5, ry=3  area=47.1239  perimeter=25.906
  [2] rectangle    origin=(1, 1), 8x4  area=32  perimeter=24

> save
Saved 2 shape(s) to 'shapes.json'.

> clear
Cleared 2 shape(s).

> load
Loaded 2 shape(s) from 'shapes.json'.

> exit
Goodbye.
```

## Running tests

```bash
python -m pytest tests/ -v
```

## Project structure

```
task_cli/
├── main.py                  # entry point
├── vector_editor/
│   ├── __init__.py
│   ├── shapes.py            # shape dataclasses + abstract base
│   ├── store.py             # in-memory shape registry
│   ├── persistence.py       # JSON save / load
│   ├── commands.py          # command handlers + dispatch table
│   ├── cli.py               # REPL loop
│   └── colors.py            # ANSI colour helpers
└── tests/
    ├── test_shapes.py
    ├── test_store.py
    ├── test_commands.py
    └── test_persistence.py
```

## JSON file format

```json
{
  "version": 1,
  "shapes": [
    {"type": "oval",      "params": {"cx": 0, "cy": 0, "rx": 5, "ry": 3}},
    {"type": "rectangle", "params": {"x": 1, "y": 1, "width": 8, "height": 4}}
  ]
}
```
