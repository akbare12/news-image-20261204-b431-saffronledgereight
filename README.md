# Saffron Ledger Eight

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/akbare12/news-image-20261204-b431-saffronledgereight/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/akbare12/news-image-20261204-b431-saffronledgereight/reward.svg)](https://make.fun/bounty/news-image-20261204)

A 1024x1024 news image for Friday 4 December 2026: 30 verified stories
(3 heroes, 11 scenes, 16 also items), a large pinned world map, a KPI
ticker and a date-check quarantine note for stories dated 3 December
or earlier. The Hormuz tanker story is shown only as an unverified CLAIM.

`gen.py` renders `entry.png` at build time with PIL. `main.py` is
standard-library only and copies `entry.png` into
`MAKEFUN_OUTPUT_DIR` (default `out/`), byte-identically on every run.
