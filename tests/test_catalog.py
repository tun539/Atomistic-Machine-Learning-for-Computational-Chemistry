import csv
import io
import json
import tempfile
import unittest
from pathlib import Path

from atlas.catalog import ROOT, build, csv_text, parse, select

SAMPLE = """# Methods
- [Navigation](#item)

### Recently added or updated models
- [One](https://example.com/one) Models energies.

## Family A
### Kernel
- [One](https://example.com/one)
<br>Predicts forces.
- [One](https://example.com/alternate_(v1))
Another implementation.
"""


class CatalogueTests(unittest.TestCase):
    def test_duplicates_and_implementations(self):
        records = parse(SAMPLE)
        self.assertEqual(len(records), 2)
        row = next(r for r in records if len(r["mentions"]) == 2)
        self.assertEqual(row["categories"], ["Recently updated", "Family A"])
        self.assertEqual(row["tags"], ["energy", "forces"])
        self.assertEqual([m["line"] for m in row["mentions"]], [5, 9])
        self.assertIn("https://example.com/alternate_(v1)", [r["url"] for r in records])

    def test_unsafe_and_malformed_entries(self):
        for line in ("- [X](file:///bad) desc", "- [X](https://x", "- missing link",
                     "- [X](https://example.com)"):
            with self.subTest(line=line), self.assertRaises(ValueError):
                parse("## Test\n" + line)

    def test_search_filters_compose(self):
        rows = parse(SAMPLE)
        self.assertEqual(len(select(rows, "one forces", "Family A", "energy")), 1)
        self.assertFalse(select(rows, "forces", tag="QM/MM"))
        self.assertFalse(select(rows, "", kind="Paper or DOI"))

    def test_csv_and_html_are_safe_and_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "README.md"
            path.write_text("## Demo\n- [=SUM](https://example.org) </script> in source.")
            rows = build(path, Path(tmp), "local")
            self.assertEqual(json.loads((Path(tmp)/"catalog.json").read_text())["records"], rows)
            self.assertEqual(next(csv.DictReader(io.StringIO(csv_text(rows))))["name"], "'=SUM")
            self.assertNotIn("</script> in source", (Path(tmp)/"index.html").read_text())

    def test_fork_indexes_all_source_bullets(self):
        content = (ROOT / "README.md").read_text(encoding="utf-8")
        source = content.split("### Recently added or updated models", 1)[1]
        count = sum(line.lstrip().startswith(("- [", "* [")) for line in source.splitlines())
        rows = parse(content)
        self.assertEqual(sum(len(r["mentions"]) for r in rows), count)
        self.assertEqual(len(rows), len(set(r["id"] for r in rows)))
        self.assertGreater(len(rows), 100)
