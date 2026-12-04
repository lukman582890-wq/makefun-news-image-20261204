# makefun-news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/lukman582890-wq/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/lukman582890-wq/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One image summing up Friday 4 December 2026's world news: a Russian strike on a Kyiv shopping mall, US senators grilling Nvidia's chief over China chips, Haitian and Salvadoran forces retaking a gang-held base, Kim Jong Un's return from his first state visit to China, France's hottest year on record, and Philippine VP Sara Duterte's impeachment-trial testimony — laid out as a one-page newspaper front page.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

This copies `entry.png` to `out/entry.png`. The program is a deterministic pure copy: two runs produce identical bytes.

## How the image was made

`entry.png` (1024×1024) was drawn by `render.py` with Pillow from the day's wire reports (Reuters, Meteo-France, public news wires): a masthead naming the date, a lead story panel with a drawn Kyiv skyline, and five story cards with simple geometric icons, each with a region tag, headline and short summary.

<sub>Entered on [make.fun](https://make.fun/?ref=mb1qf1ej&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
