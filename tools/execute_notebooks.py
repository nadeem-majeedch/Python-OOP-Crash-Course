"""Execute every code cell in each course notebook and embed the real outputs.

This guarantees that (a) every code cell actually runs top to bottom without
errors and (b) the outputs shown in the rendered notebook correspond exactly
to the code.

Cells tagged "intentional-error" and empty cells are skipped.  Execution is
sequential per notebook, each notebook getting a fresh namespace, so later
cells can use names defined by earlier cells (exactly like a Jupyter kernel).

Usage:
    python tools/execute_notebooks.py [--notebook course/01_...ipynb ...]
"""

from __future__ import annotations

import argparse
import contextlib
import io
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def execute_cells(nb: dict) -> None:
    namespace: dict = {}
    cell_index = 0
    for cell in nb["cells"]:
        cell_index += 1
        if cell["cell_type"] != "code":
            continue
        source = "".join(cell["source"]).strip()
        tags = cell.get("metadata", {}).get("tags", [])
        if "intentional-error" in tags:
            cell["execution_count"] = None
            cell["outputs"] = []
            continue
        if not source:
            cell["execution_count"] = None
            cell["outputs"] = []
            continue

        buffer = io.StringIO()
        try:
            with contextlib.redirect_stdout(buffer):
                exec(compile(source, f"<cell {cell_index}>", "exec"), namespace)
        except Exception as exc:  # noqa: BLE001 - report the failure to the caller
            msg = f"CELL {cell_index} FAILED ({type(exc).__name__}): {exc}"
            print(msg, file=sys.stderr)
            raise SystemExit(f"{msg}\n--- source ---\n{source}")

        outputs = []
        text = buffer.getvalue()
        if text:
            outputs.append({"name": "stdout", "output_type": "stream", "text": text.splitlines(keepends=True)})
        cell["execution_count"] = cell_index
        cell["outputs"] = outputs


def main() -> None:
    parser = argparse.ArgumentParser(description="Execute notebook code cells and embed outputs")
    parser.add_argument("notebooks", nargs="*", help="notebook paths (default: all in course/)")
    args = parser.parse_args()

    course_dir = ROOT / "course"
    notebooks = args.notebooks or sorted(course_dir.glob("*.ipynb"))

    for path in notebooks:
        path = pathlib.Path(path)
        nb = json.loads(path.read_text(encoding="utf-8"))
        execute_cells(nb)
        path.write_text(json.dumps(nb, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"executed {path.name}")


if __name__ == "__main__":
    main()
