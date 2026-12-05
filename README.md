# Front Page — December 5, 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/jas1229/musegame-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/jas1229/musegame-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

A one-image summary of December 5, 2026's world news, drawn as a dense
newspaper front page. Entry for the
[make.fun bounty "Sum up 5 December's world news in one image"](https://make.fun/bounty/news-image-20261205)
($100 pot, 50 places).

## The image

`entry.png` (1024x1024, 477,840 bytes) is a front page titled
"THE WORLD TODAY" with 32 verified stories from Saturday, December 5, 2026:

- **13 top stories with drawn scenes** — the F-16 crash near the Strait
  of Hormuz and the pilot's rescue, the Fort Hood shooter's firing-squad
  execution, the Fujian tunnel fire (26 killed), the Reko Diq mine attack,
  Mike Waltz named press secretary, Gaza rain flooding displacement camps,
  Russian strikes on Ukraine, the markets slide, China's Tianwen-2
  asteroid sample, Ghana and South Africa nearing the 2027 Women's World
  Cup, the Billie Holiday pardon, Lani Pallister's three swimming golds,
  and Pretorius's record cricket centuries.
- **19 further stories in compact text blocks** — the Saudi response to
  the Houthis, the Zaporizhzhia ceasefire proposal, Belgium's coalition
  strain, the AfD's state-premier bid, the Irish mother-and-baby home
  remains, the Tunisia migrant boat, the Malang bullying death, the Havana
  leaflet flight, the OECD's Argentina downgrade, the MI6 chief's Ukraine
  casualty figures, Christine Lagarde's WEF chair offer, the nuclear-ban
  treaty's first review, the CIA/FBI/USDA breaches, the US tornado threat,
  Nvidia's 10-Q delay, the expected Fed hike, Asia LNG, Brazil's Canada
  trade move, and the G20 summit snub.

Every figure was verified against a primary outlet (Reuters, AP, BBC, CNN,
NYT, CNSA, OECD, ICAN, NWS/SPC) before rendering; the source outlets are
named in the image footer.

## How to run

```sh
python3 main.py
```

`main.py` (Python 3.13, standard library only) copies the bundled
`entry.png` to `/output/entry.png`. It needs no network and is
deterministic: two runs write byte-identical output.

## Files

- `entry.png` — the submitted image (1024x1024 PNG)
- `main.py` — the entry program (copies `entry.png` to `/output/entry.png`)
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet
