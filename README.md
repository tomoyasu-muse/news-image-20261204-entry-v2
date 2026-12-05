# 4 December 2026 — The World in One Day (v2)

[![make.fun bounty](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/tomoyasu-muse/news-image-20261204-entry-v2/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/tomoyasu-muse/news-image-20261204-entry-v2/reward.svg)](https://make.fun/bounty/news-image-20261204)

A program that writes one image summing up the world news of
**Friday 4 December 2026** to `/output/entry.png`, entered in the
[make.fun bounty "Sum up 4 December's world news in one image"](https://make.fun/bounty/news-image-20261204).

This is version 2. Version 1 omitted the Senegal boat tragedy; v2
adds it as a full panel, keeping Papua as the lead.

## What the image shows

A newspaper front page with the date **4 DECEMBER 2026** in extra
large type and four stories, each a 4 December development
cross-checked across several news sources reporting that day:

- At least 62 people are killed in riots across Indonesia's Papua
  region, police say on Friday — 39 of them in Wamena, 69 injured,
  more than 11,000 evacuated. The unrest followed an attack on a
  Papuan student dormitory in Kendari and false reports that 18
  students had died
- A migrant pirogue that left Bargny, Senegal, on 19 November ran
  aground off Mauritania. Bargny officials say 395 were aboard and
  171 survived, so 224 are feared missing; the IOM counts 176
  survivors and says the exact toll is still unconfirmed. The image
  says "feared missing", never "confirmed dead"
- Kyiv declares a day of mourning after a Russian drone hits the Oasis
  shopping centre, killing four and injuring 31, on the third straight
  day of daytime strikes; Ukraine fires hundreds of drones into Russia
  and Germany promises more IRIS-T missiles, as both sides summon
  ambassadors over an alleged Burnham–Macron call transcript
- Nvidia chief Jensen Huang tells a US Senate hearing that the firm's
  AI chips were smuggled to China, the NSA and big tech firms warn
  that AI threatens encryption, and Bitcoin falls to a two-year low
  near $52,000

A ticker adds the Seoul appeals court cutting former president Yoon
Suk Yeol's term from 30 to 23 years, the Abby Choi murder verdicts
in Hong Kong, Edmundo Gonzalez returning to Venezuela, Canada
dropping its 2030 climate target, India's top court clearing Adani's
Mumbai slum rebuild, Norway's wealth fund buying three UK malls,
and US prosecutors seeking five years for ex-NSA John Bolton.

Stories from earlier days — the deaths of Warren Buffett and Michael
Caine on 1 December, and the 3 December stories of Kim Jong Un's
China visit, the Epstein files bill and the California deluge — were
deliberately left out, even where they were still being reported on
4 December. The Senegal boat itself was first reported on 2 December;
it is included only for its 4 December developments (the AP feature
from Bargny, the African Commission statement, the prime minister's
visit and survivors returning).

## How it works

`entry.png` is drawn by `frontpage.py` (Python + Pillow) before
submission. `main.py` (Python 3.13, standard library only) copies
that finished image to `/output/entry.png`, so two runs in the
offline grading sandbox always write exactly the same bytes.

Run the drawing locally:

```sh
python3 frontpage.py
```

Run the entry point locally:

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
