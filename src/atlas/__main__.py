"""Delegate `python -m atlas build|check|search` to `atomistic_studio`."""

import subprocess
import sys

from atomistic_studio.cli import main as cli_main


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    return subprocess.call([sys.executable, "scripts/build_site.py", *a[1:]]) if a[:1] == ["build"] else cli_main(a)


if __name__ == "__main__":
    raise SystemExit(main())
