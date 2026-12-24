#!/usr/bin/env python3
"""Write one forwarding page per old address in redirects.json, plus 404.html."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = "https://klmlabs.app"

ENGLISH = {"lang": "en", "title": "This page has moved", "link": "Go to the new page"}
SPANISH = {"lang": "es-MX", "title": "Esta página cambió de dirección", "link": "Ir a la nueva página"}

# The script forwards with the query and #anchor. The meta refresh cannot keep them, so it sits in
# <noscript>, where it never races the script.
FORWARD = """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | KLM Labs</title>
<link rel="canonical" href="{target}">
<script>location.replace("{target}" + location.search + location.hash)</script>
<noscript><meta http-equiv="refresh" content="0; url={target}"></noscript>
</head>
<body>
<p>{title}. <a href="{target}">{link}</a></p>
</body>
</html>
"""

NOT_FOUND = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found | KLM Labs</title>
</head>
<body>
<p>Page not found. KLM Labs is now at <a href="{SITE}/">klmlabs.app</a></p>
</body>
</html>
"""


def main():
    redirects = json.loads((ROOT / "redirects.json").read_text())
    for old, new in redirects.items():
        words = SPANISH if "/es/" in old else ENGLISH
        page = ROOT / old.strip("/") / "index.html"
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(FORWARD.format(target=SITE + new, **words), encoding="utf-8")
    (ROOT / "404.html").write_text(NOT_FOUND, encoding="utf-8")


if __name__ == "__main__":
    main()
