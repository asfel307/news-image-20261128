# The World Today — 28 November 2026

[![news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/c/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/asfel307/news-image-20261128/rank.svg)](https://make.fun/c/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/asfel307/news-image-20261128/reward.svg)](https://make.fun/c/news-image-20261128)

A one-page newspaper front page summing up the world's news of
Saturday, 28 November 2026: a masthead with the date, one lead story
and five more stories from four continents, drawn with Pillow.

## The six stories

1. **Blast beside Afghan school kills 10, wounds 110** — An explosion
   at a mining-explosives depot beside a school in Asadabad, Kunar
   province, killed 10 people, most of them children, and wounded 110.
   Officials blamed negligence at the depot.
2. **Taiwan votes nuclear power back in; KMT keeps Taipei** — Voters
   backed reviving nuclear power, about 7.4 million to 4.6 million,
   ending the nuclear-free policy. The KMT held Taipei as Chiang
   Wan-an beat Puma Shen; the DPP gained ground, taking Taichung.
3. **Record drone night over Russia and Ukraine** — Russia said it
   shot down 1,246 Ukrainian drones overnight, a record claim that
   could not be independently verified. Kyiv said Russia launched 162
   drones and proposed a Black Sea ceasefire for grain exports.
4. **Houthi missile at Riyadh stopped; two aid workers killed in
   Gaza** — Saudi defences stopped a Houthi missile aimed at Riyadh,
   the third weapon fired at the kingdom in 72 hours. An Israeli
   strike killed two aid workers of Médecins Sans Frontières in Gaza
   City.
5. **Conservatives sweep Victoria, ending 12 years of Labor rule** —
   Australia's conservatives won a landslide in Victoria's state
   election. Jess Wilson is set to become premier.
6. **Stocks rebound as AI fears ease; Germany passes record budget**
   — The S&P 500 rose 1.6% and Shanghai jumped 3.7%. Germany passed
   a record €556 billion budget for 2027, and Brent crude held near
   $91 a barrel.

Sources: AP, Reuters, CNN, Al Jazeera, Taiwan Central Election
Commission. All events were reported on 28 November 2026.

## How to run

Render the image (needs Pillow):

```sh
python3 render.py
```

This writes `entry.png` (1024x1024) next to `render.py`. Rendering is
deterministic: two runs produce byte-identical files. The entry
program itself is stdlib-only and just copies that image:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/ni28-out python3 -P -s main.py
```

## Files

- `render.py` — draws `entry.png` with Pillow (deterministic output)
- `main.py` — stdlib-only; copies `entry.png` to `$MAKEFUN_OUTPUT_DIR`
- `entry.png` — the submitted image, 1024x1024
- `LICENSE` — MIT
