"""REPL (Read-Eval-Print Loop) for the vector editor."""

from __future__ import annotations

from vector_editor.colors import bold, cyan, dim
from vector_editor.commands import COMMANDS
from vector_editor.store import ShapeStore


_BANNER = """\
+----------------------------------+
|       Vector Editor  v1.0        |
+----------------------------------+
"""


def run() -> None:
    """Start the interactive editor session."""
    store = ShapeStore()
    print(bold(_BANNER))
    print(dim("Type 'help' for a list of commands.\n"))

    while True:
        try:
            raw = input(cyan("> ")).strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            break

        if not raw:
            continue

        parts = raw.split()
        cmd_name, args = parts[0].lower(), parts[1:]

        handler = COMMANDS.get(cmd_name)
        if handler is None:
            print(
                f"Unknown command '{cmd_name}'. "
                + dim("Type 'help' for available commands.")
            )
        else:
            handler(args, store)
