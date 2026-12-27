"""Check every internal link, image and video in the built site resolves,
and that the addresses store listings and the games' Settings use still
exist: the studio-wide /privacy/, and /<slug>/privacy/ for every listed
game in _data/games.yml (each game's policy lives in its own folder)."""
import pathlib, re, sys
from urllib.parse import urldefrag

site = pathlib.Path(sys.argv[1])
# games.yml is read by its "- slug:" entries, so this needs no YAML library.
games = re.split(r"^- ", (pathlib.Path(__file__).parent.parent / "_data/games.yml").read_text(encoding="utf-8"), flags=re.M)[1:]
MUST, bad = ["privacy/index.html"], []
for g in games:
    slug = re.search(r"^slug: *(\S+)", g, re.M).group(1)
    privacy = re.search(r"^  privacy: *(\S+)", g, re.M)
    if re.search(r"^  listed: *true", g, re.M) and not privacy:
        bad.append(f"listed game {slug} has no privacy page")
    if privacy and privacy.group(1) != f"/{slug}/privacy/":
        bad.append(f"{slug}: privacy should be /{slug}/privacy/, not {privacy.group(1)}")
    if privacy:
        MUST.append(f"{slug}/privacy/index.html")
bad += [f"missing required page /{m}" for m in MUST if not (site / m).exists()]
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
