"""Delegate `python -m atlas build|check|search` to `atomistic_studio` & `scripts/build_site.py`."""

from __future__ import annotations

import subprocess
import sys

from atomistic_studio.cli import main as cli_main


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args and args[0] == "build":
        return subprocess.call([sys.executable, "scripts/build_site.py", *args[1:]])
    return cli_main(args)


if __name__ == "__main__":
    raise SystemExit(main())
