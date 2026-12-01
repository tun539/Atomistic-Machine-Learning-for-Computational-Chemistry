"""Read the upstream Markdown listing, preserving every source occurrence."""

import csv
import hashlib
import html
import io
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
BULLET = re.compile(r"^\s*[-*]\s+\[([^\]]+)\]\(")
TAGS = {
    "energy": r"\benerg(?:y|ies)\b",
    "forces": r"\bforces?\b",
    "electron density": r"\b(?:electron|electronic|charge) densit(?:y|ies)\b",
    "dynamics": r"\b(?:molecular dynamics|MD)\b",
    "equivariance": r"\bequivariant\b",
    "periodic systems": r"\b(?:periodic|crystals?|crystalline)\b",
    "QM/MM": r"\bQM/MM\b",
}
CSV_FIELDS = ["id", "name", "categories", "tags", "kind", "url", "description", "lines"]


def primary_link(line, start):
    depth = 1
    for pos in range(start, len(line)):
        if line[pos] == "(":
            depth += 1
        if line[pos] == ")":
            depth -= 1
        if depth == 0:
            return line[start:pos], line[pos + 1:].strip()
    raise ValueError("Unclosed primary Markdown link")


def clean(text):
    text = re.sub(r"<br\s*/?>", " ", text, flags=re.I)
    return " ".join(html.unescape(text).split())


def source_kind(url):
    host = (urlsplit(url).hostname or "").lower()
    if host in {"github.com", "gitlab.com", "bitbucket.org"}:
        return "Code repository"
    if host == "huggingface.co":
        return "Model hub"
    if any(host == site or host.endswith("." + site) for site in
           ("arxiv.org", "doi.org", "acs.org", "nature.com", "wiley.com", "scitation.org")):
        return "Paper or DOI"
    return "Project or other source"


def parse(text):
    category = section = ""
    current = None
    mentions = []
    for line_number, line in enumerate(text.splitlines(), 1):
        if line.startswith("## "):
            category, section, current = line[3:].strip(), "", None
            continue
        if line.startswith("### "):
            section, current = line[4:].strip(), None
            continue
        if not category and section != "Recently added or updated models":
            continue
        match = BULLET.match(line)
        if match:
            try:
                url, rest = primary_link(line, match.end())
                parts = urlsplit(url)
                if parts.scheme not in ("https", "http") or not parts.hostname or re.search(r"\s", url):
                    raise ValueError("Expected an HTTP(S) source URL")
            except ValueError as exc:
                raise ValueError(f"README.md line {line_number}: {exc}") from exc
            current = {"name": match[1].strip(), "url": url, "line": line_number,
                       "category": category or "Recently updated", "section": section, "parts": [rest]}
            mentions.append(current)
        elif re.match(r"^\s*[-*]\s+", line):
            raise ValueError(f"README.md line {line_number}: expected a linked catalogue entry")
        elif current and line.strip() and not line.lstrip().startswith("<!--"):
            current["parts"].append(line.strip())

    records = {}
    for mention in mentions:
        name, url = mention["name"], mention["url"]
        key = name.casefold() + "\n" + url.rstrip("/")
        record = records.setdefault(key, {
            "id": hashlib.sha256(key.encode()).hexdigest()[:16], "name": name, "url": url,
            "kind": source_kind(url), "categories": [], "mentions": [],
        })
        description = clean(" ".join(mention.pop("parts")))
        if not description:
            raise ValueError(f"Missing description at README.md line {mention['line']}")
        mention["description"] = description
        record["mentions"].append(mention)
        if mention["category"] not in record["categories"]:
            record["categories"].append(mention["category"])
    if not records:
        raise ValueError("No catalogue entries found in README.md")
    for record in records.values():
        descriptions = list(dict.fromkeys(m["description"] for m in record["mentions"]))
        record["description"] = " ".join(descriptions)
        searchable = record["name"] + " " + record["description"]
        record["tags"] = [tag for tag, pattern in TAGS.items() if re.search(pattern, searchable, re.I)]
    return sorted(records.values(), key=lambda r: (r["name"].casefold(), r["url"]))


def select(records, query="", category=None, tag=None, kind=None):
    terms = query.casefold().split()
    def matches(record):
        fields = [record["name"], record["description"], record["url"], record["kind"],
                  *record["categories"], *record["tags"], *(m["section"] for m in record["mentions"])]
        text = " ".join(fields).casefold()
        return (all(term in text for term in terms) and (not category or category in record["categories"])
                and (not tag or tag in record["tags"]) and (not kind or kind == record["kind"]))
    return [record for record in records if matches(record)]


def csv_text(records):
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=CSV_FIELDS, lineterminator="\n")
    writer.writeheader()
    for record in records:
        row = {key: record[key] for key in ("id", "name", "url", "kind", "description")}
        row.update(categories=" | ".join(record["categories"]), tags=" | ".join(record["tags"]),
                   lines=" | ".join(str(m["line"]) for m in record["mentions"]))
        writer.writerow({key: "'" + v if v.lstrip().startswith(("=", "+", "-", "@")) else v
                         for key, v in row.items()})
    return out.getvalue()


def build(readme, out, revision):
    raw = readme.read_bytes()
    records = parse(raw.decode("utf-8"))
    info = {"schema": 1, "revision": revision, "readme_sha256": hashlib.sha256(raw).hexdigest(),
            "records": records}
    out.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(info, ensure_ascii=False, separators=(",", ":"))
    (out / "catalog.json").write_text(payload + "\n", encoding="utf-8")
    (out / "catalog.csv").write_text(csv_text(records), encoding="utf-8")
    template = (ROOT / "atlas" / "template.html").read_text(encoding="utf-8")
    (out / "index.html").write_text(template.replace("__CATALOG__", payload.replace("<", "\\u003c")),
                                    encoding="utf-8")
    return records
