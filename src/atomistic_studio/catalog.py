"""Catalogue parser, inverted index, taxonomy & CSV/BibTeX/README/agent exporter."""

import csv
import hashlib
import html
import io
import json
import re
from pathlib import Path
from urllib.parse import quote_plus as qp
from urllib.parse import urlsplit

from .registry import TAXONOMY

ROOT = Path(__file__).resolve().parents[2]
_B, _T = re.compile(r"^\s*[-*]\s+\[([^\]]+)\]\("), re.compile(r"[a-z0-9][a-z0-9+/.-]*")
TAGS = {"energy": r"\benerg(?:y|ies)\b", "forces": r"\bforces?\b", "stress": r"\bstress", "electron density": r"\b(?:electron|charge) densit", "dynamics": r"\b(?:dynamics|MD|trajector)", "equivariance": r"\b(?:equivariant|E\(3\)|SE\(3\))\b", "periodic": r"\b(?:periodic|crystal|material)", "QM/MM": r"\bQM/MM\b", "uMLIP": r"\b(?:universal|foundation model|pretrained|UMA|MACE|MatterSim|SevenNet|Orb|CHGNet|M3GNet)\b", "quantum-hardware": r"\b(?:wavefunction|Schr[oö]dinger|quantum|DFT|Hamiltonian|orbital)\b"}
PAPERS = "arxiv.org doi.org acs.org nature.com wiley.com scitation.org science.org".split()
SEC = {"without SQM fearure": "Without SQM Feature", "with SQM feature": "With SQM Feature", "Universal model": "Universal Models", "Graph Domain models": "Graph Domain Models", "Transformer Domain": "Transformer Domain Models", "Empirical force field": "Empirical Force Fields", "Tools and potentials": "Tools & Potentials", "Recently added or updated models": "Recently Added or Updated", "": "Core"}
FIX = {"FemiNet": "FermiNet", "NerualForceFild": "NeuralForceField", "DFA_recommeder": "DFA_recommender", "UNA": "UMA", "tocorrect": "to correct", "menchmarks": "benchmarks", "pakcages": "package", "tutarial": "tutorial", "variationallyenhanced": "variationally enhanced", "usinga": "using a", "submited": "submitted", "automatical": "automatic", "ab inito": "ab initio", "filedschnet": "fieldschnet", "is python package": "is a Python package", "It present ": "Presents ", "equivalence maintenance": "equivariance", ",The ": ", the ", ".they ": ". They "}
_LD = re.compile(r"^(?:welcome to [^!]+!|here,?\s*|in this (?:work|study),?\s*|is an? |about |(?:official (?:implementation|repository)|this is (?:the official implementation)?) (?:of|for)(?: the)?(?: paper)?\s+|this is a |(?:we|they) (?:have )?(?:further )?(?:present|propose|introduce|demonstrate|explore|highlight|develop|report)(?:ed|s)? (?:that )?|this (?:work|package|repository) (?:contains|provides|presents?|propose[ds]?|hosts)(?: an implementation of)?\s+|the resulting model,?\s*)", re.I)


def _clean(raw):
    s = html.unescape(re.sub(r"<br\s*/?>", " ", raw, flags=re.I))
    for p, r in ((r"\(?\[REQUEST\s+CODE\]\(([^)]+)\)\)?", r"([Code Request](\1))"), (r"\bREQUEST\s+CODE\b", "(Code Request)"), (r"\bNotebook\b", ""), (r"\b(effi?|fi|fl) (cient|ect|eld|ow)", r"\1\2"), (r"This package is part of (QU[^,]+?) Part of the \1 package,", r"Part of the \1 package,")):
        s = re.sub(p, r, s, flags=re.I)
    s = " ".join(re.sub("|".join(map(re.escape, FIX)), lambda m: FIX[m[0]], s).split())
    for _ in range(3):
        if (s2 := _LD.sub("", s).strip()) == s:
            break
        s = s2
    s = s.rstrip(",")
    return s.capitalize() if s.isupper() else (s[0].upper() + s[1:] if s and s[0].islower() and not s.startswith(("mlcolvar ", "eSEN ")) else s)


def _link(s, i0):
    d = 1
    for i in range(i0, len(s)):
        d += (s[i] == "(") - (s[i] == ")")
        if not d:
            return s[i0:i], s[i + 1 :].strip()
    raise ValueError("Unclosed link")


def source_kind(url):
    h = (urlsplit(url).hostname or "").lower()
    if h in {"github.com", "gitlab.com", "bitbucket.org"}:
        return "Code repository"
    return "Model hub" if h == "huggingface.co" else ("Paper or DOI" if any(h == p or h.endswith("." + p) for p in PAPERS) else "Project or other source")


def parse_catalog(text):
    cat, rs, cur, recs = "", "", None, {}
    for ln, s0 in enumerate(text.splitlines(), 1):
        if s0.startswith(("## ", "### ")):
            cat, rs, cur = (s0[3:].strip(), "", None) if s0.startswith("## ") else (cat, s0[4:].strip(), None)
        elif not cat and rs != "Recently added or updated models":
            continue
        elif m := _B.match(s0):
            u, rest = _link(s0, m.end())
            sp = urlsplit(u)
            if sp.scheme not in ("https", "http") or not sp.hostname or re.search(r"\s", u):
                raise ValueError(f"line {ln}: URL")
            nm = m[1].strip()
            k = nm.casefold() + "\n" + u.rstrip("/")
            cur = {"line": ln, "category": cat or "Recently updated", "section": SEC.get(rs, rs), "parts": [rest]}
            recs.setdefault(k, {"id": hashlib.sha256(k.encode()).hexdigest()[:16], "name": FIX.get(nm, nm), "url": u, "kind": source_kind(u), "mentions": []})["mentions"].append(cur)
        elif re.match(r"^\s*[-*]\s+", s0):
            raise ValueError(f"line {ln}: link")
        elif cur and (s := s0.strip()) and not s.startswith("<!--"):
            cur["parts"].append(s)
    if not recs:
        raise ValueError("Empty")
    for r in recs.values():
        for m in r["mentions"]:
            d = _clean(" ".join(m.pop("parts")))
            if not d:
                raise ValueError(f"desc {m['line']}")
            m["description"] = d
        r["categories"], r["sections"] = [list(dict.fromkeys(m[x] for m in r["mentions"])) for x in ("category", "section")]
        r["description"] = " ".join(dict.fromkeys(m["description"] for m in r["mentions"]))
        r["tags"] = [t for t, pat in TAGS.items() if re.search(pat, r["name"] + " " + r["description"], re.I)]
    return sorted(recs.values(), key=lambda r: (r["name"].casefold(), r["url"]))


def _tx(r):
    return " ".join([r["name"], r["description"], r["kind"], *r["categories"], *r.get("sections", ()), *r["tags"]]).casefold()


def build_inverted_index(records):
    idx = {}
    for i, r in enumerate(records):
        for tk in set(_T.findall(_tx(r))):
            if len(tk) >= 2:
                idx.setdefault(tk, []).append(i)
    return idx


def select_records(records, query="", category=None, tag=None, kind=None, inverted_index=None, section=None):
    tm, pool, sf, ii = query.casefold().split(), records, (section or "").casefold(), inverted_index is not None
    if tm and ii:
        if not (ids := set.intersection(*({i for tk, a in inverted_index.items() if w in tk for i in a} for w in tm))):
            return []
        pool = [records[i] for i in sorted(ids)]
    return [r for r in pool if (not category or category in r["categories"]) and (not sf or any(sf in s.casefold() for s in r.get("sections", ()))) and (not tag or tag in r["tags"]) and (not kind or kind == r["kind"]) and (ii or all(w in f"{_tx(r)} {r['url']}".casefold() for w in tm))]


def taxonomy_tree(records):
    t = {}
    for _, c, s, rid in sorted((m["line"], m["category"], m["section"], r["id"]) for r in records for m in r.get("mentions", ())):
        t.setdefault(c, {}).setdefault(s, set()).add(rid)
    return [{"category": c, "count": len(set().union(*sc.values())), "sections": [{"section": s, "count": len(i)} for s, i in sc.items()]} for c, sc in t.items()]


def _slug(s):
    return re.sub(r"[^a-z0-9 -]", "", s.lower()).replace(" ", "-")


def render_readme_catalog(records, live_url):
    b, tree, by = live_url.rstrip("/") + "/", taxonomy_tree(records), {}
    for r in records:
        for m in r["mentions"]:
            by.setdefault((m["category"], m["section"]), []).append((r, m["description"]))
    ov, sb = [f"**{len(records)} models** · **{len(tree)} categories** ({sum(c['count'] for c in tree)} listings).\n\n| Category | Subsections | Models | Live |\n|---|---|---:|---|"], ["<!-- markdown-link-check-disable -->"]
    for c in tree:
        cat, qc = c["category"], qp(c["category"])
        dp = "Recently Added" if cat == "Recently updated" else cat
        u = f"{b}?tab=atlas&cat={qc}"
        subs = ", ".join(f"[{s['section']} ({s['count']})](#{_slug(s['section'] + ' ' + str(s['count']))})" for s in c["sections"])
        ov.append(f"| [**{dp}**](#{_slug(dp + ' ' + str(c['count']))}) | {subs} | {c['count']} | [Explore ↗]({u}&all=1) |")
        sb.append(f"\n### {dp} ({c['count']})")
        for s in c["sections"]:
            sec = s["section"]
            sim = TAXONOMY.get(sec, TAXONOMY.get(cat, ("umlip_distill",)))[0]
            rows = "\n".join(f"| **{r['name'].replace('|', '/')}** | [{r['kind']}]({r['url']}) | {(d[:160].rsplit(' ', 1)[0] + '…' if len(d) > 160 else d).replace('|', '/')} |" for r, d in by.get((cat, sec), ()))
            sb.append(f"#### {sec} ({s['count']})\n\n[Filter in Live Studio ↗]({u}&sec={qp(sec)}&all=1) · [Run `{sim}` Lab ↗]({b}?tab=sims&sim={sim})\n\n| Model | Source | Focus |\n|---|---|---|\n{rows}")
    return "\n".join([*ov, *sb, "<!-- markdown-link-check-enable -->"]) + "\n"


def csv_text(records):
    buf = io.StringIO(newline="")
    w = csv.writer(buf, lineterminator="\n")
    w.writerow("id name categories tags kind url description lines".split())
    w.writerows([["'" + v if v.lstrip().startswith(("=", "+", "-", "@")) else v for v in (r["id"], r["name"], " | ".join(r["categories"]), " | ".join(r["tags"]), r["kind"], r["url"], r["description"], " | ".join(str(m["line"]) for m in r["mentions"]))] for r in records])
    return buf.getvalue()


def bibtex_text(records):
    return "\n\n".join(f"@misc{{qas_{re.sub(r'[^a-z0-9]+', '_', r['name'].lower()).strip('_') or r['id']}_{r['id'][:6]},title={{{r['name']}}},howpublished={{\\url{{{r['url']}}}}},note={{{', '.join(r['categories'])} — {r['description'][:150].replace('{', '').replace('}', '')}}}}}" for r in records) + ("\n" if records else "")


def agent_compact(records, limit=8):
    return {"total": len(records), "items": [{"id": r["id"], "name": r["name"], "kind": r["kind"], "cats": r["categories"], "tags": r["tags"], "url": r["url"], "line": r["mentions"][0]["line"]} for r in records[:limit]]}


def build_catalog_bundle(source_path, revision="local"):
    sha = hashlib.sha256(raw := source_path.read_bytes()).hexdigest()
    recs = parse_catalog(raw.decode("utf-8"))
    return {"schema": "qas-catalog/2", "revision": revision, "source_sha256": sha, "readme_sha256": sha, "count": len(recs), "records": recs, "index": build_inverted_index(recs)}


def compact_json(payload):
    return json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
