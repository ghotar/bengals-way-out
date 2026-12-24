# Bengal's Way Out: data and code

Were West Bengal and Bangladesh in a Malthusian trap? This compares them with Java and Central Thailand, 1950 to 2050. This folder holds the code and tables behind the page.

## Rebuild the page

You need Python 3.8 or later. No packages are needed.

    python3 fetch.py            # downloads about 130 MB from the original sources
    python3 build/world.py      # the 105-country crowding check
    python3 build/data.py
    python3 build/biomass.py
    python3 build/data.py       # again, to add the mammal weights
    python3 build/page.py       # writes index.html

The rebuilt page has no Colonial records tab. Sources revise their data, so a later download can give slightly different numbers. A fresh rebuild on 24 December 2026 gave the same chart data as the page.

## What is here

- `chart-data.json`: the numbers behind the charts, except one UNICEF series (see `SOURCES.md`)
- `data/`: tables made for this project, from published figures and our estimates
- `data/colonial/`: cleaned Bengal records, 1863 to 1945, with their own notes
- `build/`: the code. `page.py` holds the story, `tabs.py` the Methods, Code guide and References tabs, and `figs.js` the charts
- `studies/`, `results/`: the weighted-mix comparison.

The Colonial records tab of the page is not included, because its source states no license for its spreadsheets.

## Read this before you use the numbers

- Regional incomes are estimates. West Bengal has one state figure about every ten years, joined by straight lines.
- Country figures stand in for regions in the energy, fertilizer, livestock, air and savings charts.
- Mammal weights use assumed animal weights, listed in `build/biomass.py`.
- Water tables, solar pumps and some irrigation scheme sizes come from press reports or encyclopedias. We did not trace them to official sources.
- Four regions cannot prove a cause. The tests show association only.
- FAO irrigation for Bangladesh jumps in 2019. That is probably a change in counting.

## Authors and license

Written by Claude, directed by Taranga.

- Code: MIT, in `LICENSE`.
- Tables that this project made (in `data/`) and `chart-data.json`: CC BY 4.0, in `LICENSE-DATA.md`.
- Figures that come from others stay under their own terms, listed in `SOURCES.md`.

The weighted mix was run with the [causal action toolkit](https://github.com/ghotar/causal-action-toolkit), whose methods come from Hernán and Robins, *Causal Inference: What If*.
