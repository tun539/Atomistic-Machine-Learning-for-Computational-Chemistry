"""Check discovery, persistence and the exact exported evidence in headless Chrome."""

import json
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

from playwright.sync_api import expect, sync_playwright


def main():
    build = Path("build").resolve()
    data = json.loads((build / "catalog.json").read_text(encoding="utf-8"))
    with sync_playwright() as playwright, TemporaryDirectory() as scratch:
        browser = playwright.chromium.launch(channel="chrome")
        page = browser.new_page(viewport={"width": 390, "height": 844})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto((build / "index.html").as_uri())
        counts = Counter(row["name"] for row in data["records"])
        name = next((key for key, count in counts.items() if 1 < count < 8), data["records"][0]["name"])
        page.get_by_role("searchbox").fill(name)
        while page.get_by_role("button", name="Show more models").is_visible():
            page.get_by_role("button", name="Show more models").click()
        entries = page.locator("article").filter(has=page.get_by_role("heading", name=name, exact=True))
        expect(entries).to_have_count(counts[name])
        entries.first.get_by_role("button").click()
        page.get_by_role("button", name="Compare shortlist (1)").click()
        expect(page.get_by_role("table")).to_contain_text(name)
        page.reload()
        expect(page.get_by_role("button", name="Compare shortlist (1)")).to_be_visible()
        with page.expect_download() as download:
            page.get_by_role("button", name="Export shortlist").click()
        dest = Path(scratch) / "shortlist.json"
        download.value.save_as(dest)
        saved = json.loads(dest.read_text(encoding="utf-8"))
        assert saved["readme_sha256"] == data["readme_sha256"]
        assert len(saved["records"]) == 1 and saved["records"][0] in data["records"]
        assert saved["records"][0]["name"] == name
        page.get_by_role("searchbox").fill("no_match_for_fixture_8723")
        expect(page.get_by_text("No matches.", exact=False)).to_be_visible()
        page.get_by_role("button", name="Reset filters").click()
        expect(page.locator("#count")).to_have_text(f"{len(data['records'])} of {len(data['records'])} records")
        assert not errors, errors
        browser.close()


if __name__ == "__main__":
    main()
