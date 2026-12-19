"""Check every internal link, image and video in the built site resolves,
and that the addresses store listings use still exist."""
import pathlib, re, sys
from urllib.parse import urldefrag

site = pathlib.Path(sys.argv[1])
MUST = ["privacy/index.html", "mahjong-retreat/privacy/index.html"]
bad = [f"missing required page /{m}" for m in MUST if not (site / m).exists()]
for page in site.rglob("*.html"):
    html = page.read_text(encoding="utf-8")
    for ref in re.findall(r'(?:href|src|poster)="([^"]+)"', html):
        url, _ = urldefrag(ref)
        if not url or url.startswith(("http:", "https:", "mailto:", "data:")):
            continue
        target = (site / url.lstrip("/")) if url.startswith("/") else (page.parent / url)
        if target.is_dir() or url.endswith("/"):
            target = target / "index.html"
        if not target.exists():
            bad.append(f"{page.relative_to(site)} -> {ref}")
for b in bad:
    print("  " + b)
print(f"CHECK result={'fail' if bad else 'pass'} pages={len(list(site.rglob('*.html')))} broken={len(bad)}")
sys.exit(1 if bad else 0)
