# the-world-in-one-day-6-dec-2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/kurakmisan/the-world-in-one-day-6-dec-2026/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/kurakmisan/the-world-in-one-day-6-dec-2026/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

The World in One Day — one 1024×1024 newspaper page that sums up Sunday 6 December 2026 in a single image: 30 dated world news stories, 13 hand-drawn vector scenes, a "Sunday in UTC" strip, a "Sunday in Numbers" strip, a pin map of where it happened, and a DATE CHECK box listing the near-miss events that were deliberately left out. Every story on the page happened or was first reported on 6 December 2026, each with its sources.

## What's on the page

- **13 drawn cards** — Gambia's election count, Hadjar's maiden F1 pole in Abu Dhabi, Gukesh's must-win chess Game 10, the 200th North London derby, the Doha Forum, Bitcoin near $43,200, Ukraine's all-day power cuts, record December rain in Japan, the F-16 friendly-fire probe, the Beach Soccer AFCON final, the last two NBA Cup quarter-finals, the Tokyo Grand Slam and the Hero World Challenge.
- **17 more stories** in the "Also on Sunday 6 December" list, from the Revierderby to the Fed decision due on Wednesday.
- **Strips** — six moments in UTC and six numbers that defined the day.
- **Map** — numbered pins for every card (Bitcoin is global, so it has no pin).
- **DATE CHECK** — nine events from 4–5 December that look like 6 December news but are not.

## Run it

```sh
python3 main.py
```

`main.py` (Python 3.13, standard library only, no network) validates the shipped `entry.png` — JPEG magic, 1024×1024 dimensions, size under 1 MiB, and the COM segment carrying the page's alt text — then copies it byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`) and re-reads the output to prove the copy is exact. Two runs produce byte-identical output.

The page itself was drawn with Pillow from a small vector-scene generator (not part of this repo); the image is the deliverable and `main.py` is its verified carrier.

## Sources

Reuters, AP, IEC, FIA, Chess.com, FIDE, TNT Sports, Al Jazeera, QNA, Gulf Times, Binance, CoinMarketCap, Ukrenergo, DTEK, TBS, WSJ, CAF, AFP, NBA, ESPN, IJF, NBC Sports, BBC, NFL, DP World Tour, DNE Africa, PTI, Infobae, BoM, CNBC, ESPNU, Fed.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
