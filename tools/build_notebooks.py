"""Build the course .ipynb notebooks from the content files in tools/content/.

Each content file is plain text with cell separators::

    ## CELL: md

    Markdown text...

    ## CELL: code

    print("hello")

    ## CELL: code tags=intentional-error

    raise ValueError("demo")

Supported tags: intentional-error (cell is skipped by the output executor).
The first markdown cell may start with "# Title" which is used to name the
notebook; each file's DOC header is optional.

Usage:
    python tools/build_notebooks.py [--out course]
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT_DIR = ROOT / "tools" / "content"

KERNELSPEC = {
    "display_name": "Python 3",
    "language": "python",
    "name": "python3",
}

LANGUAGE_INFO = {
    "codemirror_mode": {"name": "ipython", "version": 3},
    "file_extension": ".py",
    "mimetype": "text/x-python",
    "name": "python",
    "nbconvert_exporter": "python",
    "pygments_lexer": "ipython3",
    "version": "3.13",
}

CELL_HEADER = re.compile(r"^## CELL: (md|code)(?: tags=([\w,\-]+))?\s*$")


def make_cell(kind: str, tags: list[str], source: str) -> dict:
    source = source.strip("\n")
    cell = {
        "cell_type": "markdown" if kind == "md" else "code",
        "metadata": {},
        "source": (source + "\n").splitlines(keepends=True),
    }
    if kind == "code":
        cell["execution_count"] = None
        cell["outputs"] = []
    if tags:
        cell["metadata"]["tags"] = tags
    return cell


def parse_content(text: str) -> list[dict]:
    lines = text.splitlines()
    cells: list[dict] = []
    current: list[str] = []
    kind: str | None = None
    tags: list[str] = []

    def flush() -> None:
        nonlocal current, kind, tags
        if kind is not None:
            cells.append(make_cell(kind, tags, "\n".join(current)))
        current, kind, tags = [], None, []

    for line in lines:
        m = CELL_HEADER.match(line)
        if m:
            flush()
            kind = m.group(1)
            tags = (m.group(2) or "").split(",") if m.group(2) else []
        else:
            current.append(line)
    flush()
    return cells


def notebook_metadata() -> dict:
    return {
        "kernelspec": KERNELSPEC,
        "language_info": LANGUAGE_INFO,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Build course notebooks")
    parser.add_argument("--out", default=str(ROOT / "course"))
    parser.add_argument("files", nargs="*", help="content files to build (default: all)")
    args = parser.parse_args()

    out_dir = pathlib.Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    files = sorted(CONTENT_DIR.glob("*.txt"))
    if args.files:
        files = [CONTENT_DIR / f for f in args.files]

    built = []
    for path in files:
        text = path.read_text(encoding="utf-8")
        cells = parse_content(text)
        if not cells:
            print(f"WARNING: {path.name} has no cells", file=sys.stderr)
            continue
        # Name the notebook from the first markdown heading.
        first_md = next((c for c in cells if c["cell_type"] == "markdown"), None)
        first_line = "".join(first_md["source"]) if first_md else ""
        title_match = re.match(r"^#\s+(.+)$", first_line)
        title = title_match.group(1).strip() if title_match else path.stem
        nb = {
            "cells": cells,
            "metadata": {
                "kernelspec": KERNELSPEC,
                "language_info": LANGUAGE_INFO,
                "title": title,
            },
            "nbformat": 4,
            "nbformat_minor": 5,
        }
        # File name: "01_Introduction_to_OOP.txt" -> "01_Introduction_to_OOP.ipynb"
        out_name = path.stem + ".ipynb"
        out_path = out_dir / out_name
        out_path.write_text(json.dumps(nb, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        built.append((str(out_path), len(cells), title))

    for path, n, title in built:
        print(f"built {path} ({n} cells) — {title}")
    print(f"total: {len(built)} notebooks")


if __name__ == "__main__":
    main()
