# The Friday Ledger — Friday 27 November 2026 (v3)

[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/ayangg88/news-image-20261127-v3/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/ayangg88/news-image-20261127-v3/reward.svg)](https://make.fun/bounty/news-image-20261127)

A one-page ledger that sums up Friday 27 November 2026 in a single image: 29 stories across 7 regions, all of which happened or were first reported that day. The date in large type, a UTC timeline of the day, thirteen numbered drawn scenes, a day-in-numbers rail, sixteen more stories in brief, a map of where it happened, and a date-check box naming the earlier-day events this page leaves out — so the Kuwait drone strike, the Cairo tanker fire, the postponed Macy's parade and the other Thursday stories are not passed off as Friday's news.

## The entry

`main.py` (Python 3.13, standard library only) writes the image held in this repository to `/output/entry.png`. It checks the PNG magic bytes and the 1 MiB size limit, writes the file, then reads it back to confirm the bytes match. No network; two runs write identical bytes.

## The image

`entry.png` is a 1024×1024 PNG drawn as a newspaper front page titled "Friday 27 November 2026". The stories, all from that day's reporting:

- **New Zealand:** the coalition falls one seat short in the final count — 65 of 130, with the Opportunity Party's 7 MPs holding the balance
- **Wall Street:** the S&P 500 gains 1.60% to 7,297, capping its best week in over a year
- **The Gulf:** Iran says a tanker hit its mines in the Strait of Hormuz (one side's claim, labelled as such); a Houthi strike sets the Aramco refinery at Jazan ablaze
- **Brussels:** the EU summit fails on Ukraine's €45bn loan
- **Ukraine:** Russia fires 155 drones in one night; 110 are downed
- **Washington:** hackers breach the US Air Force cloud (Cloud One)
- **Gaza:** Israeli strikes kill 10
- **Melbourne:** North Melbourne beat Melbourne 44–18 for a first AFLW three-peat
- **Tokyo:** inflation 2.9%, Nikkei jumps 2.11%
- **Madrid:** Spain's campaign ends before Sunday's vote
- **Darfur:** RSF raids kill 14
- **Belgrade:** students pick chemist Saičić for president
- In brief: Karachi collapse, UK reservists, Kim's nuclear vow, Gukesh–Sindarov Game 3 drawn, six North Koreans returned, SAP's 10,000+ job cuts, Ebola past 12,000, and more

## Run it

```sh
python3 main.py
```

The image lands at `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`).

## Bounty

Built for the make.fun bounty [news-image-20261127](https://make.fun/bounty/news-image-20261127) — "Sum up 27 November's world news in one image". Top 50 entries share a $100 pool.

Referral code: `ye9vf8mj`

## License

MIT — see [LICENSE](LICENSE).
