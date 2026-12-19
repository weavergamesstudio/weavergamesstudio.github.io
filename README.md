# weavergamesstudio.github.io

Weaver Games' website, built by GitHub Pages' own Jekyll from `main`: a push
to `main` is live a minute later, so work goes through a pull request.

## Addresses that must never move

Store listings and the games' Settings link to these:

- `/privacy/`: the studio-wide privacy policy, one section per game
  (`#shard-horizon`, `#mahjong-retreat`). Plain HTML that loads nothing from
  anyone else. Moved here from the retired `weavergamesstudio/privacy` repo.
- `/mahjong-retreat/privacy/`: Mahjong Retreat's own policy.

Update a policy's date with any change, before the game update that needs it
ships, and check the store forms (Data safety, App Privacy) still agree.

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
that both privacy addresses still exist.
