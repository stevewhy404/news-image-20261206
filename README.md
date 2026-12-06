[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/stevewhy404/news-image-20261206/rank.svg)](https://make.fun/leaderboard)
[![reward](https://make.fun/badge/news-image-20261206/stevewhy404/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

# The World Today — 6 December 2026

A newspaper front page summing up the world news of Sunday 6 December 2026
in one image: the Fort Hood gunman executed by firing squad, a tunnel fire
in China that killed 26, the Reko Diq mine attack in Pakistan, a US F-16
down near the Strait of Hormuz, Saudi-led coalition strikes on the Houthis,
Trump naming Mike Waltz press secretary, John Bolton jailed for six months,
and the UK spy chief's toll of 600,000 Russian troops killed in Ukraine.

## How it works

`draw.py` renders `entry.png` (1024×1024) with PIL from the day's reported
news. `main.ts` copies that image to `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `/output`). No network is used at run time.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
