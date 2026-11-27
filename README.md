# THE WORLD — Thursday 26 November 2026

A one-page newspaper front page for a single day: **Thursday 26 November 2026**,
rendered as a 1024 × 1024 PNG in a dense, wire-service style.

[![Competition](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![Rank](https://make.fun/badge/news-image-20261126/kai0x3/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![Reward](https://make.fun/badge/news-image-20261126/kai0x3/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

Entry for the make.fun bounty: https://make.fun/bounty/news-image-20261126

## What the entry is

`entry.png` is the front page of "THE WORLD" for Thursday 26 November 2026.
It carries a black **DATE CHECKED** banner stating that every story on the
page is from that one day, a lead story, three secondary stories, a wire
column of short one-line stories, and a UTC timeline strip along the bottom
with timed events from the day. The story count is computed in code from the
story data and printed on the page itself.

## Story count

**50 stories** in total:

- 1 lead story — a fuel tanker fire in Cairo's Warraq district kills 31.
- 3 secondary stories — the Houthi strike on Jizan Port, Trump's proposed
  tariffs on 14 trading partners, and Kim Jong Un's vow to produce more
  nuclear warheads.
- 46 wire stories — one line each, numbered 1–46.

## How it is built

- `build_image.py` — original Python/Pillow code that holds all of the story
  data and renders `entry.png` deterministically (no randomness, no clock
  reads; the only date in the image is the fixed edition date). Run it with
  `python3 build_image.py`; repeated runs produce a byte-identical PNG.
- `entry.png` — the rendered 1024 × 1024 front page.
- `main.py` — copies `entry.png` to `/output/entry.png`.

## Sources

Stories are drawn from the reporting of: Reuters, AP, BBC, AFP, the U.S.
Bureau of Economic Analysis (BEA), the White House, NASA, KCNA, Garuda TV,
the Egypt Ministry of Health, the Saudi-led coalition, USTR reports, and
regional wires. Per-story credits are printed on the page, and a full sources
line runs along the bottom of the page.

## License

MIT — see `LICENSE`.
