# Clean tables, Bengal 1863-1945

| File | What it holds |
|---|---|
| bengal-births-deaths-1901-1945.csv | Registered births and deaths, by sex where printed. One fixed territory: Bengal as in 1912-47, without the Chittagong Hill Tracts. |
| district-births-deaths-1901-1945.csv | Birbhum, 24 Parganas, Khulna, Malda, Dacca. No figures for 1921-23 and 1944. |
| district-infant-deaths-1925-1940.csv | Infant deaths per 1,000 births, same five districts, with gaps. |
| district-population-1901-1941.csv | All 28 districts. 1901-31 from the 1931 census (Part II, table II) on 1931 borders; 1941 on 1941 borders, so do not join 1941 to the rest without care. |
| five-districts-population-1901-1941-fixed-borders.csv | The five study districts on 1941 borders (West Bengal Statistical Abstract 1947, table 1). |
| bengal-deaths-by-cause-1877-1919.csv | Cholera, smallpox, plague, fevers and others. The territory changes in 1905 and 1912. |
| bengal-age-sex-1901-1911.csv | Census age groups. The two years cover different territory. |
| rice-prices-1863-1920.csv | Common rice, rupees per maund (82.286 lb), seven markets. |

## Read this before you model
- Registers missed many events. For 1921-30 the 1931 census officer estimated about 42 births and 35 deaths per 1,000; the registers give 27.6 and 24.5.
- `birth_rate_calculated_on_printed_base` is our calculation, count divided by the reports' population. It is not a copy of a printed rate. The base is the last census for the whole decade (from 1942, an official yearly estimate).
- Malda births 1920: the count gives 32.75, but the book prints 30.5. We kept the count. `birth_rate` uses the population of that year. Use the second for trends.
- The 1941 census is probably too high. This lowers `birth_rate` and `death_rate` for 1931-41, in Bengal and in the districts. For Bengal, `birth_rate_official` and `death_rate_official` use the official mid-year estimates instead (1940: births 31.5 against 28.4, deaths 20.8 against 18.7).
- `count_type` says if a count was printed or worked back from a printed rate. `note` marks unclear digits.
- Malda 1941-43 is too low to believe.
- In the all-district file, the districts add up exactly to every printed division total for 1901-31 and to the province total for 1941. An earlier version had misread digits, so do not use `district-population-1901-1941-fixed-borders.csv`.
- Five-district file: Dacca 1901 (2,616,989) has one digit that is unclear in the 1947 table. The 1931 census supports it: that table gives 2,605,389 on slightly different borders, and the gap of 11,600 fits the gaps of 12,600 (1911), 12,965 (1921) and 14,811 (1931). The same comparison corrected Dacca 1921 to 3,169,901 and Malda 1911 to 1,026,739. Birbhum 1901 comes from the 1951 census volume, and the 1931 census gives the same number.
- The rice price test: eight correlations were run. Births, same year, -0.54 (-0.80 to -0.11); births, next year, +0.40 (-0.07 to 0.72). The two point opposite ways.
- Midnapur rice prices for 1889-90 use the 1894-95 volume; the earlier volume has a misprint.
