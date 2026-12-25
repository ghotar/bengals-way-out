# Sources and terms

The license of this folder covers our code and our own work. The underlying figures stay under the terms of their sources. Please credit them.

| Source | Used for | Terms |
|---|---|---|
| Kummu and others, Zenodo 10.5281/zenodo.18429133 | District income | CC BY 4.0 |
| Maddison Project Database 2023, 10.34894/INZBF2 | Income since 1950 | CC BY 4.0 |
| FAOSTAT | Fertilizer, land, livestock, methane, irrigation | CC BY 4.0, unless a dataset says otherwise |
| World Bank Open Data | Income, births, trade, air, savings | See the World Bank terms of use for datasets |
| Our World in Data | Energy, land use, solar, body mass, population | Its own work is CC BY. The original sources keep their terms: Energy Institute, U.S. EIA, HYDE, IRENA, Ember, Global Carbon Project, NCD-RisC, UN |
| Department of Census and Statistics, Sri Lanka | Rice harvests by season, 2015 to 2025 (`data/sri-lanka-paddy-seasons.csv`) | Official statistics. Cite the department |
| FAO trade data | Sri Lanka's rice imports (`data/sri-lanka-rice-imports.csv`) | CC BY 4.0, unless a dataset says otherwise |
| Herdt and Capule 1983; Dalrymple 1986; World Bank 1976; Visva-Bharati study 176; Sri Lanka Department of Agriculture | New rice varieties and West Bengal's yields (`data/rice-varieties.csv`, `data/west-bengal-rice-yield.csv`) | Cite the reports |
| FAO, through Our World in Data | Rice yields in 16 countries, 2000 to 2024 (`data/rice-yields-16-countries.csv`) | CC BY 4.0 |
| *The Economic Weekly*, 1952 to 1962 | Figures cited from single articles (`data/economic-weekly-findings.csv`) | The articles belong to EPW and are not copied here. Read them at epw.in |
| NASA POWER, power.larc.nasa.gov | Hourly sunshine, temperature and wind in Sri Lanka, 2022 to 2024 (`studies/sri-lanka-sun-wind/`) | Free to use. Cite NASA POWER |
| Ceylon Electricity Board plan 2025-2044; Sri Lanka Energy Balance 2023; IRENA costs for 2025 | Inputs to the sun and wind plan | Cite the publishers. The reports are not copied here |
| V-Dem, through Our World in Data | Democracy index on the Sri Lanka tab | Cite V-Dem |
| Natural Earth | Map outline | Public domain |
| UN World Urbanization Prospects | City sizes | See the UN terms |
| PSMSL; Becker and others 2020; Jaroenongard 2021 | Sea level | Cite the papers and PSMSL |
| Gapminder, Systema Globalis; World Bank SP.DYN.SMAM.FE | Women's age at first marriage | CC BY 4.0. Downloaded by `fetch.py` |
| Mitchell, *International Historical Statistics*, through Our World in Data | Births and deaths before 1950 | Downloaded by `fetch.py`, not included here. Cite Mitchell (2013) |
| UN World Population Prospects and FAO, through Our World in Data | Births, deaths, nitrogen, yields and calories by country (`data/haber-*.csv`) | CC BY 4.0 for Our World in Data's work. Cite the UN and FAO |
| Erisman and others 2008; Smil, through Our World in Data | People fed by synthetic nitrogen | CC BY 4.0. Cite the authors |
| Filmer, Friedman and Schady (2009), *World Bank Economic Review* 23(3) | Son preference, a few published figures | Cite the article |
| *The Economic Weekly* and *Economic and Political Weekly*, epw.in | Our counts of title words by issue | Titles are not included. The magazine's terms do not allow it |
| National censuses, partly through Wikipedia, citypopulation.de and statoids.com | District populations | Cite the census |
| Digital South Asia Library, Statistical Abstracts of British India | Some cleaned colonial tables | No license found for the spreadsheets. Not included; see https://dsal.uchicago.edu/statistics/ |
| Bengal census and public health reports, Internet Archive scans | Cleaned colonial tables | Historical government reports |

`data/main-page-series.csv` also holds figures from India's Sample Registration System, national health surveys, the Vanhanen index and state records. Cite those sources, not this folder, for a single figure.

**Fertilizer in West Bengal before 1980** (in `data/main-page-series.csv`)

- 1964 to 1974 are state totals of N, P and K, from Table 8 of the World Bank's *Eastern Region Foodgrain Production Review: West Bengal* (1976), divided by the net farmland in its Table 10. The report gives net farmland only to 1967-68 and says it barely grew after that, so later years use the 1967-68 area. Tea and other plantation crops are left out.
- The report's total for 1969-70 (55,467 tons) does not match its parts, which add up to 65,467. We used the parts.
- 1961 to 1963 and 1975 to 1979 are still estimates from India's average, scaled to meet the state's 1980 figure. They run too high in most years we could check. The jump from 22.9 in 1974 to 32.7 in 1975 is where the two sources meet, not a real rise.
- "Both Bengals" uses the same state figures, mixed with Bangladesh's.
