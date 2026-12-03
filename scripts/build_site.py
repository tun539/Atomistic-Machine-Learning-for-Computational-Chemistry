"""Compile Studio, 8 sims, slimmed bundle, llms.txt & offline ZIP."""

import argparse
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from atomistic_studio import catalog as cat_m
from atomistic_studio import registry as reg

ST, AR = ROOT / "studio", re.compile(r'((?:href|src)=["\'])([^"\'?#]+\.(?:css|js))(["\'])')


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path)
    ap.add_argument("--source", type=Path, default=ROOT / "data" / "catalog_sources.md")
    ap.add_argument("--update-readme", action="store_true")
    a = ap.parse_args(argv)
    try:
        rev = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True, stderr=subprocess.DEVNULL).strip()
    except (subprocess.SubprocessError, OSError):
        rev = "local"
    cat = cat_m.build_catalog_bundle(a.source, rev)
    rs, cnt, sha, cj, lu = cat["records"], cat["count"], cat["source_sha256"], cat_m.compact_json, reg.LIVE_URL
    if a.update_readme:
        rp, s, e = ROOT / "README.md", "<!-- CATALOG:START -->", "<!-- CATALOG:END -->"
        t = rp.read_text(encoding="utf-8")
        if (i := t.find(s)) < 0 or (j := t.find(e)) < i:
            raise ValueError("Missing markers")
        rp.write_text(f"{t[:i + len(s)]}\n{cat_m.render_readme_catalog(rs, lu).strip()}\n{t[j:]}", encoding="utf-8")
        print(f"Updated README.md ({cnt})")
        if a.out is None:
            return 0

    from atomistic_studio.sims import run_all_sims

    out = (a.out or ROOT / "_site").resolve()
    if out in {ROOT, ST}:
        ap.error("Bad --out")
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(ST, out, ignore=shutil.ignore_patterns("index.html"))

    sims, prd, now = run_all_sims(), json.loads((ST / "prds" / "benchmarks.prd.json").read_text(encoding="utf-8")), datetime.now(timezone.utc)
    slim = {"schema": cat["schema"], "revision": rev, "source_sha256": sha, "count": cnt, "taxonomy": cat_m.taxonomy_tree(rs), "index": cat["index"], "records": [{k: r[k] for k in "id name url kind categories sections tags description".split()} | {"lines": [m["line"] for m in r["mentions"]]} for r in rs]}
    tag = rev[:8] if rev != "local" else now.strftime("%Y%m%d%H%M%S")
    llms = f"# Atomistic & Quantum Studio\n> {cnt} models, {len(sims)} sims, `qas-mcp`, 7 CI oracles.\n- Live: {lu}\n- Repo: {reg.REPO_URL}\n- CLI: `qas sim <id> --agent`\n## Sims\n" + "\n".join(f"- `{s[0]}`: {s[1]} — {s[2]}" for s in reg.SIM_META) + "\n## Sources\n" + "\n".join(f"- {s['pillar']}: {s['url']}" for s in reg.SOURCES) + "\n"
    idx = AR.sub(lambda m: f"{m[1]}{m[2]}?v={tag}{m[3]}" if (out / m[2]).is_file() else m[0], (ST / "index.html").read_text(encoding="utf-8").replace("__QAS_BUNDLE__", cj({"catalog": slim, "sims": sims, "prd": prd}).replace("<", "\\u003c")))
    sm = "\n".join(f"<url><loc>{lu}{p}</loc></url>" for p in ("", "llms.txt", "llms-full.txt", "catalog.json"))
    for fn, txt in (("index.html", idx), ("catalog.json", cj(cat) + "\n"), ("catalog.csv", cat_m.csv_text(rs)), ("catalog.bib", cat_m.bibtex_text(rs)), (".nojekyll", ""), ("llms.txt", llms), ("llms-full.txt", llms + "## Metrics\n" + "\n".join(f"- `{k}`: {cj(v['metrics'])}" for k, v in sims.items()) + "\n"), ("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {lu}sitemap.xml\n"), ("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}\n</urlset>\n'), ("build-info.json", cj({"revision": rev, "builtAt": now.strftime("%Y-%m-%dT%H:%M:%SZ"), "models": cnt, "simulations": len(sims), "sourceSha256": sha}) + "\n")):
        (out / fn).write_text(txt, encoding="utf-8")

    zp = out / "atomistic-studio-offline.zip"
    with ZipFile(zp, "w", ZIP_DEFLATED) as zf:
        for f in sorted(out.rglob("*")):
            if f.is_file() and f.name != zp.name:
                zf.write(f, Path("AtomisticQuantumStudio") / f.relative_to(out))
    with ZipFile(zp) as zf:
        if bad := zf.testzip():
            raise OSError(f"Corrupt ZIP: {bad}")
    print(f"Built {cnt} models & {len(sims)} sims into {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
