"""Verify the README examples, including a clean retest on a temporary copy."""
import csv
import json
import re
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "skills/google-search-seo/scripts"


def invoke(script, *args, status=0):
    proc = subprocess.run([sys.executable, str(TOOLS / script), *args],
                          capture_output=True, encoding="utf-8", cwd=ROOT, timeout=30)
    if proc.returncode != status:
        raise SystemExit(f"{script} returned {proc.returncode}, expected {status}. {proc.stderr}")
    return json.loads(proc.stdout)


def audit(target, status):
    return invoke("seo_audit.py", target, "--base-url", "https://example.com/",
                  "--expect-indexable", "pricing/index.html", "--expect-noindex", "preview/index.html",
                  "--summary", status=status)


with tempfile.TemporaryDirectory() as tmp:
    site = Path(tmp) / "site"
    shutil.copytree(ROOT / "examples/site", site)
    before = audit(site, 1)
    assert before["pages_scanned"] == before["pages_found"] == 3
    assert {g["code"] for g in before["groups"]} == {"PUBLIC_NOINDEX", "EXPECTED_NOINDEX"}
    preview = site / "preview/index.html"
    preview_source = preview.read_text(encoding="utf-8")
    tag = '<meta name="robots" content="noindex">'
    preview.write_text(preview_source.replace(tag, ""), encoding="utf-8")
    both_wrong = audit(site, 1)
    assert both_wrong["html_expectations"]["conflicts"] == 2
    assert {"PUBLIC_NOINDEX", "EXPECTED_NOINDEX_MISSING"} <= {g["code"] for g in both_wrong["groups"]}

    file = site / "pricing/index.html"
    file.write_text(file.read_text(encoding="utf-8").replace(tag, ""),
                    encoding="utf-8")
    missing = audit(site, 1)
    assert missing["html_expectations"]["conflicts"] == 1
    assert "EXPECTED_NOINDEX_MISSING" in {g["code"] for g in missing["groups"]}

    preview.write_text(preview_source, encoding="utf-8")
    after = audit(site, 0)
    assert after["html_expectations"] == {"requested": 2, "checked": 2, "conflicts": 0}
    assert [g["code"] for g in after["groups"]] == ["EXPECTED_NOINDEX"]

    paired = Path(tmp) / "language examples"
    shutil.copytree(ROOT / "examples/hreflang", paired)
    for edited, referring in (("en", "de"), ("de", "en")):
        page = paired / edited / "index.html"
        original = page.read_text(encoding="utf-8")
        link = f'<link rel="alternate" hreflang="{referring}" href="https://example.com/{referring}/">'
        assert original.count(link) == 1
        for omit in (False, True, False):
            page.write_text(original.replace(link, "") if omit else original, encoding="utf-8")
            check = invoke("seo_audit.py", paired, "--base-url", "https://example.com/", "--summary")
            assert check["coverage"]["alternate_pages_matched"] == (3 if omit else 4)
            assert [g["code"] for g in check["groups"]] == (["HREFLANG_RETURN"] if omit else [])
            if omit:
                finding = check["groups"][0]["examples"][0]
                assert finding["file"] == f"{referring}/index.html"
                assert f"{edited}/index.html" in finding["message"]

report = invoke("gsc_compare.py", "examples/traffic/before.csv", "examples/traffic/after.csv")
assert report["exported"]["click_change"] == -85 and report["matched"]["click_change"] == 4
translated = invoke("gsc_compare.py", "examples/traffic/before.fr.csv", "examples/traffic/after.csv")
assert {**translated, "tables": report["tables"]} == report
assert report["opposite_click_directions"]
assert report["scope_review"]["interpretation"] == "descriptive_only"
# Keep the tiny browser demo in sync with the actual sample data.
demo = (ROOT / "docs/index.html").read_text(encoding="utf-8")
periods = json.loads(re.search(r"const exportsByPeriod = (.+?);", demo)[1])
assert len(periods) == 2
for name, data in zip(("before", "after"), periods):
    with (ROOT / f"examples/traffic/{name}.csv").open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
        assert len(rows) == len(data)
        assert data == {row["Top queries"]: int(row["Clicks"]) for row in rows}
print("PASS: all examples matched the expected results")
