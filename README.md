# Vector Editor CLI

A lightweight command-line vector editor that lets you create, inspect, and
delete 2-D shapes in an interactive REPL session.

## Supported shapes

| Shape   | Parameters              | Extra info                 |
|---------|-------------------------|----------------------------|
| point   | x y                     | –                          |
| segment | x1 y1 x2 y2             | length shown as perimeter  |
| circle  | cx cy radius            | area and circumference     |
| square  | x y side                | area and perimeter         |

## Requirements

- Python **3.10+** (uses `match`/`case` and union types)
- No third-party packages required

## Running

```bash
python main.py
```

## Commands

```
add point   <x> <y>
add segment <x1> <y1> <x2> <y2>
add circle  <cx> <cy> <radius>
add square  <x> <y> <side>

list            – show all shapes with their IDs
info <id>       – show detailed info for one shape
delete <id>     – remove a shape by ID
clear           – remove all shapes

help            – show this command list
exit            – quit the editor
```

## Example session

```
> add point 1 2
Created [1] point      x=1, y=2

> add circle 0 0 5
Created [2] circle     center=(0, 0), r=5  area=78.5398  perimeter=31.4159

> add segment 0 0 3 4
Created [3] segment    (0, 0) → (3, 4)  perimeter=5

> list
Shapes (3):
  [1] point      x=1, y=2
  [2] circle     center=(0, 0), r=5  area=78.5398  perimeter=31.4159
  [3] segment    (0, 0) → (3, 4)  perimeter=5

> info 2
Shape [2]
  Type       : circle
  Parameters : center=(0, 0), r=5
  Area       : 78.5398
  Perimeter  : 31.4159

> delete 1
Deleted shape [1].

> list
Shapes (2):
  [2] circle     center=(0, 0), r=5  area=78.5398  perimeter=31.4159
  [3] segment    (0, 0) → (3, 4)  perimeter=5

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
├── main.py               # entry point
├── vector_editor/
│   ├── __init__.py
│   ├── shapes.py         # shape dataclasses + abstract base
│   ├── store.py          # in-memory shape registry
│   ├── commands.py       # command handlers + dispatch table
│   ├── cli.py            # REPL loop
│   └── colors.py         # ANSI colour helpers
└── tests/
    ├── test_shapes.py
    ├── test_store.py
    └── test_commands.py
```
