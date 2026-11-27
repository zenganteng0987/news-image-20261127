[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/zenganteng0987/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/zenganteng0987/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# The Daily Atlas — Friday 27 November 2026

One image that sums up the world news of Friday 27 November 2026,
drawn as the front page of a real newspaper: masthead, big date,
headline story, hero illustration, a world map with numbered pins,
one named source per story, and a DATE CHECK strip naming what was
deliberately left out.

## What is on the page

- **Hero — Thanksgiving storm batters the US East Coast:** 900,000
  customers without power, winds to 70 mph, 1,708 flights delayed and
  417 cancelled; the 100th Macy's Thanksgiving Day Parade put off for
  the first time in 100 years, to Saturday 28 November 08:30.
  (The Times)
- **Kuwait:** Iranian drones kill 2 Italian technicians; Tehran denies
  it. (Reuters)
- **Gaza:** overnight Israeli strikes kill 10, including Hamas official
  Khaled Abu Nada. (AP)
- **Jazan, Saudi Arabia:** Houthi projectile hits the Aramco refinery;
  1 Nepalese worker killed. (Reuters)
- **Strait of Hormuz:** two tankers strike mines; Brent crude settles
  at $96.57. (Reuters)
- **Zurich:** FIFA confirms a cyberattack; 12+ GB claimed stolen.
  (Reuters)
- **Ibiza:** diesel tanker Med Emre capsizes; 1 dead, 7,000 tonnes of
  diesel aboard. (Reuters)
- **Ottawa:** Canada's top court rules today on Quebec's Bill 21.
  (The Globe and Mail)
- **Beijing:** China warns Japan over South China Sea disputes.
  (Xinhua)
- **Brussels:** 24 states back a €45bn Ukraine loan. (European Council)

Every number and date on the image matches the reported stories.
Events of 26 November are marked 26 NOV; the DATE CHECK strip names
the stories left out on purpose and why.

## How to run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3.13, standard library only, no network) copies
`entry.png` to the output directory and verifies it: a whole PNG,
1024x1024 pixels, under 1 MiB. Running it twice writes identical
bytes.
