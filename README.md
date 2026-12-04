# Friday 4 December 2026 — The World in One Page

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/akbare12/news-image-20261204-b41-sidebarleft/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/akbare12/news-image-20261204-b41-sidebarleft/reward.svg)](https://make.fun/bounty/news-image-20261204)

A sidebar-left broadsheet summing up Friday 4 December 2026 in one
1024×1024 image: a dark left rail with the date, a pinned dot-matrix
world map, the day in numbers and an honest timeline; an asymmetric
grid of 13 illustrated lead cards on the right; 28 further stories in
ALSO TODAY (14–41); and a red DATE CHECK box quarantining stories
that belong to earlier days.

Every story carries its sources and a status badge
(OFFICIAL / REPORTED / CONFIRMED / CLAIM / TODAY). Claims are labelled
as claims, and events from before Friday keep their real dates.

## Build

`gen.py` (Pillow, build-time only) renders `entry.png` deterministically;
`main.py` is standard-library only and copies `entry.png` into
`$MAKEFUN_OUTPUT_DIR` (default `out/`).
