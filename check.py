#!/usr/bin/env python3
"""Check that every address the old site had forwards to its page on klmlabs.app, and that the page answers 200."""
import http.client
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HOST = "klmlabs.app"
LAST_FULL_SITE = "eec0498"  # the last commit before the site was retired
HUBS = {
    "construction-calc": "construction-calculator",
    "desk-clock": "flip-clock",
    "invoice-creator": "invoice-maker",
    "pdf-esign": "esign-app",
    "pdf-scanner": "pdf-scanner",
}


def old_pages():
    files = subprocess.run(
        ["git", "ls-tree", "-r", "--name-only", LAST_FULL_SITE],
        cwd=ROOT, check=True, capture_output=True, text=True,
    ).stdout.splitlines()
    return {f for f in files if Path(f).name == "index.html"}


def expected_path(page):
    folders = Path(page).parent.parts
    return "/" + "".join(f"{part}/" for part in (HUBS[f] if i == 0 else f for i, f in enumerate(folders)))


def page_errors(page, path):
    html = (ROOT / page).read_text(encoding="utf-8")
    target = re.escape(f"https://{HOST}{path}")
    lang = "es-MX" if "/es/" in path else "en"
    wanted = {
        "language": f'<html lang="{lang}">',
        "canonical": f'<link rel="canonical" href="{target}">',
        "script": rf'location\.replace\("{target}" \+ location\.search \+ location\.hash\)',
        "refresh": f'<meta http-equiv="refresh" content="0; url={target}">',
        "link": f'<a href="{target}">',
    }
    return [f"{page}: wrong {name}" for name, pattern in wanted.items() if not re.search(pattern, html)]


def live_errors(path):
    connection = http.client.HTTPSConnection(HOST, timeout=20)
    try:
        connection.request("GET", path, headers={"User-Agent": "Mozilla/5.0"})
        status = connection.getresponse().status  # http.client does not follow redirects
    finally:
        connection.close()
    return [] if status == 200 else [f"https://{HOST}{path}: answers {status}"]


def main():
    old = old_pages()
    now = {str(p.relative_to(ROOT)) for p in ROOT.rglob("index.html")}
    errors = [f"{page}: missing" for page in sorted(old - now)]
    errors += [f"{page}: not an old address" for page in sorted(now - old)]
    for page in sorted(old & now):
        path = expected_path(page)
        errors += page_errors(page, path) + live_errors(path)
    print("\n".join(errors) or f"{len(old)} old addresses forward to live pages")
    sys.exit(bool(errors))


if __name__ == "__main__":
    main()
