"""Verify the README examples, including a clean retest on a temporary copy."""
import json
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
    file = site / "pricing/index.html"
    file.write_text(file.read_text(encoding="utf-8").replace('<meta name="robots" content="noindex">', ""),
                    encoding="utf-8")
    after = audit(site, 0)
    assert after["html_expectations"] == {"requested": 2, "checked": 2, "conflicts": 0}
    assert [g["code"] for g in after["groups"]] == ["EXPECTED_NOINDEX"]

report = invoke("gsc_compare.py", "examples/traffic/before.csv", "examples/traffic/after.csv")
assert report["exported"]["click_change"] == -85 and report["matched"]["click_change"] == 4
assert report["opposite_click_directions"]
assert report["scope_review"]["interpretation"] == "descriptive_only"
print("PASS — release decision, control page and two CSV samples")
