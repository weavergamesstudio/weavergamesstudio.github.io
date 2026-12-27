# weavergamesstudio.github.io

Weaver Games' website, built by GitHub Pages' own Jekyll from `main`: a push
to `main` is live a minute later, so work goes through a pull request.

## Privacy pages

Every game has its own policy in its own folder, `/<slug>/privacy/`
(`/shard-horizon/privacy/`, `/mahjong-retreat/privacy/`), and that is the
address its Settings button and its store listings use. Each is plain HTML
that loads nothing from anyone else, and complete on its own: a store
reviewer reads only that page.

- **A new game:** copy `shard-horizon/privacy/index.html` to
  `<slug>/privacy/index.html`, rewrite what the game keeps, connects to and
  sells, set `privacy: /<slug>/privacy/` in `_data/games.yml`, and add a box
  for it in `/privacy/`'s "Our games". `tools/check.sh` fails a listed game
  without one.
- **`/privacy/`** is the studio-wide policy: what every game shares, and a
  box per game (`#shard-horizon`, `#mahjong-retreat`) linking its page.
  Builds and listings from before 2026-12-26 open it, so it never moves.
  Moved here from the retired `weavergamesstudio/privacy` repo.
  That repo was a project site, which takes `/privacy/` over from this
  site while its Pages is on: it was unpublished, with its source set to
  None, on 2026-12-27. If `/privacy/` ever shows GitHub's "Site not found",
  another repo is claiming the path; turn its Pages off, then rebuild this
  site with a push to `main`.

These addresses never move once a build or listing uses them. Update a
policy's date with any change, before the game update that needs it ships,
and check the store forms (Data safety, App Privacy) still agree.

## Where things live

| | |
| --- | --- |
| every game's name, pitch, art, features and store links | `_data/games.yml` |
| changelogs, newest first | `_data/changelog/<game>.yml` |
| page frame, header, footer, light/dark | `_layouts/default.html`, `assets/css/site.css`, `assets/js/theme.js` |
| game pages | `<game>/index.html`, `<game>/changelog/index.html`, `_layouts/game.html` |
| art and video | `assets/games/<game>/` (web-size copies; sources stay in the game repos) |
| fonts | `assets/fonts/` (Inter, Space Grotesk, OFL licences beside them) |

## Common changes

- **A game is released:** set its `stores.google_play` and/or
  `stores.app_store` URL in `_data/games.yml`. The Coming soon chip and banner
  go, and store buttons appear.
- **A release ships:** add an entry at the top of `_data/changelog/<game>.yml`,
  written for players.
- **Show or hide a game:** `listed: true` or `false`.

## Check before a PR

```
tools/check.sh
```

builds the site with Jekyll into `_site/` and checks every internal link and
that `/privacy/` and every listed game's `/<slug>/privacy/` exist.
