# Discord Profile Studio Website

[![CI](https://github.com/MattFor/dps.mattfor.com/actions/workflows/ci.yml/badge.svg?branch=master)](https://github.com/MattFor/dps.mattfor.com/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![|](https://img.shields.io/badge/-6e7681?style=flat)
[![Discord](https://img.shields.io/badge/Discord-5865F2?logo=discord&logoColor=white)](https://discord.gg/T2yNra8A9x)
[![Ko-fi](https://img.shields.io/badge/Ko--fi-FF5E5B?logo=kofi&logoColor=white)](https://ko-fi.com/mattfor)

The website of Discord Profile Studio, a free program that designs whole Discord profiles: guide, designs and addons.

![Four views of dps.mattfor.com in the dark theme: gears move one Discord profile, card and widget after another into view, then the editor of the start page, the designs and the guide](docs/images/showcase.gif)

## Features

- An activity card and a widget to edit in the page, saved as a file that the program imports
- Twelve finished designs with their pictures
- The page of the [addons](https://github.com/MattFor/discord-profile-studio-addons), with their files and checksums
- The guide and the command reference, built from the texts of the
  [program](https://github.com/MattFor/discord-profile-studio)
- Open to every search engine, AI crawler and archive: `robots.txt`, `sitemap.xml`, `llms.txt` and JSON-LD
- A link preview for Discord and other chat apps: `share/index.html` moves the cards of the built designs, and
  `site/images/share.gif` is its recording

## Requirements

- Python 3.12 or newer and [uv](https://docs.astral.sh/uv/) to build the site and run Python checks.
- Node.js 24 or newer for site checks and Prettier.
- A clone of the [program](https://github.com/MattFor/discord-profile-studio) for docs, translations, fonts and icons,
  and one of the [addons](https://github.com/MattFor/discord-profile-studio-addons).

## Building

Clone the three repositories into one folder, or set `DPS_APP` and `DPS_ADDONS` to existing clones:

```bash
git clone https://github.com/MattFor/discord-profile-studio
git clone https://github.com/MattFor/discord-profile-studio-addons
git clone https://github.com/MattFor/dps.mattfor.com
cd dps.mattfor.com
make site
```

View the built site in `dist/site`:

```bash
python3 -m http.server 8000 --bind 127.0.0.1 -d dist/site
```

Run tests and linters:

```bash
make test
make lint
```

## License

MIT, see [LICENSE](LICENSE). By [MattFor](https://github.com/MattFor).
The bundled web fonts come from [Barlow](https://github.com/jpt/barlow), [Chakra Petch](https://github.com/cadsondemak/Chakra-Petch), [IBM Plex](https://github.com/IBM/plex), [M PLUS](https://github.com/coz-m/MPLUS_FONTS) and [Noto](https://fonts.google.com/noto), under the
[OFL](https://openfontlicense.org).
Discord and its logo are trademarks of [Discord Inc.](https://discord.com) This project is not affiliated with Discord.
