"""Run from the repository root with python -m atlas."""

import argparse
import json
import re
import subprocess
from pathlib import Path

from .catalog import ROOT, build, csv_text, parse, select


def revision():
    result = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
                            text=True, check=False)
    return result.stdout.strip() if result.returncode == 0 else "local"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Atomistic ML Atlas · offline model discovery")
    sub = parser.add_subparsers(dest="command", required=True)
    search = sub.add_parser("search", help="Filter models using their catalogue descriptions")
    search.add_argument("query", nargs="?", default="")
    for key in ("category", "tag", "kind"):
        search.add_argument("--" + key)
    search.add_argument("--format", choices=["text", "json", "csv"], default="text")
    render = sub.add_parser("build", help="Build a portable offline HTML, JSON and CSV index")
    render.add_argument("--out", type=Path, default=Path("build"))
    render.add_argument("--revision", help="Commit used for source links")
    sub.add_parser("check", help="Validate the entire source catalogue")
    args = parser.parse_args(argv)
    readme = ROOT / "README.md"
    try:
        if args.command == "build":
            try:
                ref = args.revision or revision()
            except FileNotFoundError:
                ref = "local"
            if ref != "local" and not re.fullmatch(r"[a-f0-9]{40}", ref):
                parser.error("Revision must be a full Git commit SHA or local.")
            records = build(readme, args.out, ref)
            print(f"Built {len(records)} records. Open {args.out / 'index.html'}")
            return
        records = parse(readme.read_text(encoding="utf-8"))
        if args.command == "check":
            print(f"{len(records)} records from {sum(len(r['mentions']) for r in records)} source listings.")
            return
        matches = select(records, args.query, args.category, args.tag, args.kind)
        if args.format == "json":
            print(json.dumps(matches, indent=2, ensure_ascii=False))
        elif args.format == "csv":
            print(csv_text(matches), end="")
        else:
            for item in matches:
                print(f"{item['name']} · {', '.join(item['categories'])}\n  {item['url']}")
            print(f"{len(matches)} matches")
    except (OSError, ValueError) as exc:
        parser.exit(2, f"atlas: {exc}\n")


if __name__ == "__main__":
    main()
