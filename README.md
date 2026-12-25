# Bengal's Way Out: data and code

Were West Bengal and Bangladesh in a Malthusian trap? This compares them with Java and Central Thailand, 1950 to 2050. A second story compares West Bengal with Sri Lanka, starting from Sri Lanka's 2021 fertilizer ban. This folder holds the code and tables behind the page.

## Rebuild the page

You need Python 3.8 or later. No packages are needed.

    python3 fetch.py            # downloads about 90 MB from the original sources
    python3 build/world.py      # the 105-country crowding check
    python3 build/marriage.py   # tests for the Marriage and growth tab, and two tables it needs
    python3 build/data.py
    python3 build/biomass.py
    python3 build/data.py       # again, to add the mammal weights
    python3 build/haber.py      # tables for the Haber-Bosch tab
    python3 build/haberdata.py  # its charts, from those tables and results/haber/
    python3 build/page.py       # writes index.html

The rebuilt page has no Colonial records tab. Sources revise their data, so a later download can give slightly different numbers. A fresh rebuild on 25 December 2026 gave the same chart data as the page.

## What is here

- `chart-data.json`: the numbers behind the charts
- `data/`: tables made for this project, from published figures and our estimates
- `data/colonial/`: cleaned Bengal records, 1863 to 1945, with their own notes
- `build/`: the code. `page.py` holds the story, `bolpur.py` the From Bolpur tab, `lanka.py` the Sri Lanka tab, `growth.py` and `growth.js` the Marriage and growth tab, `haberpage.py` and `haber.js` the Haber-Bosch tab, `weekly.py`, `weekly.js` and `weekly-heads.json` The Weekly tab, `tabs.py` the Methods, Code guide and References tabs, and `figs.js` the charts
- `tools/jstor-titles/`: a Rust program that finds papers by title in JSTOR's metadata file. The page does not need it. JSTOR's file and the lists made from it are not here
- `studies/`, `results/`: the weighted-mix comparison
- `studies/haber/`, `results/haber/`: the Haber-Bosch tests. `PLAN.md` was written before they were run. The five `sub-` checks were added afterwards. To run one again, use the causal toolkit from this folder: `causal studies/haber/3-growth.study`
- `studies/sri-lanka-sun-wind/`: the hourly model behind the Sri Lanka tab's sun and wind plan, with its weather data. It writes `data/sri-lanka-sun-wind.json`

The Colonial records tab of the page is not included, because its source states no license for its spreadsheets.

## Read this before you use the numbers

- Regional incomes are estimates. West Bengal has one state figure about every ten years, joined by straight lines.
- Country figures stand in for regions in the energy, fertilizer, livestock, air and savings charts.
- Mammal weights use assumed animal weights, listed in `build/biomass.py`.
- Water tables, solar pumps and some irrigation scheme sizes come from press reports or encyclopedias. We did not trace them to official sources.
- Four regions cannot prove a cause. The tests show association only.
- Sri Lanka counts rice yield per net hectare, which makes it look about 12% higher than West Bengal's. Its FAO fertilizer figures for 2021 and 2022 are identical, so one was probably filled in.
- Crowding means people per area of farmland. It counts land that is farmed, not all land that could be farmed.
- The marriage tests compare countries. They do not prove a cause. Registers in India and Ceylon missed many births before 1950.
- `epw-issue-counts.csv` and `epw-decade-words.csv` are our own counts of words in titles. The titles are not here, because the magazine's terms do not allow it. `build/epw.py` made the counts.
- The cost of running Sri Lanka on sun and wind is an estimate. The grid cost and the daily shape of demand are our guesses.
- The Haber-Bosch tests compare countries. Food is traded, so they can miss an effect on the world as a whole. Birth and death rates for many poor countries are UN estimates, and North Korea's are modelled.
- FAO irrigation for Bangladesh jumps in 2019. That is probably a change in counting.

## Authors and license

Written by Claude, directed by Taranga.

- Code: MIT, in `LICENSE`.
- Tables that this project made (in `data/`) and `chart-data.json`: CC BY 4.0, in `LICENSE-DATA.md`.
- Figures that come from others stay under their own terms, listed in `SOURCES.md`.

The weighted mix was run with the [causal action toolkit](https://github.com/ghotar/causal-action-toolkit), whose methods come from Hernán and Robins, *Causal Inference: What If*.
