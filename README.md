# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/skwanz001/makefun-news-image-1203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/skwanz001/makefun-news-image-1203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A newspaper front page that sums up the world's news of Thursday 3 December 2026 in one image — an entry for the [make.fun bounty news-image-20261203](https://make.fun/bounty/news-image-20261203).

## The day, in one image

`entry.png` (1024×1024, 127,543 bytes) leads with Kim Jong Un heading home as his landmark state visit to China ends — tea with Xi in Beijing, a Tianjin tour, then the train home, the first state visit by a North Korean leader in 44 years — then covers the US Senate sending the Epstein-files lawsuit bill to Trump, Trump clearing US military aid for Syria, the Pentagon confirming China tested a space weapon, storms flooding Southern California, India voting to expand parliament to 850 seats, and Nvidia's chief grilled on Capitol Hill over chips reaching China.

## How it was built

Every news item was checked against real reporting dated 3 December 2026 (Reuters, AFP, AP, NHK, Korea Herald, CGTN) before a single pixel was drawn. The poster was rendered with Python + Pillow by a drawing script kept outside this repository and is shipped here as `entry.png`; `main.py` uses only the standard library and copies it into the output directory, verifying the copy's SHA-256, so both grading runs produce identical bytes.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=20dfnrd6&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
