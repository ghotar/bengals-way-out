# What it would take to run Sri Lanka on sun and wind

`model.py` balances supply and demand hour by hour over the weather of 2022 to 2024, and searches for the cheapest mix of panels, turbines and batteries that meets 95% of demand. `phases.py` prices the five-year plan. Python's standard library is enough.

```bash
python3 -I model.py weather wind results.json
python3 -I phases.py weather wind results.json
```

The first takes about 20 seconds on eight cores. The second adds the yearly plan to `results.json`.

- **Weather:** NASA POWER, hourly. Sunshine at five places, wind 50 m up at five. Hambantota's wind is included but not used.
- **Fuel use:** Sri Lanka Energy Balance 2023. **Demand growth and wind yields:** Ceylon Electricity Board, Long Term Generation Expansion Plan 2025-2044.
- **Prices:** five-year averages in 2025 dollars, set after reading IRENA's costs for 2025: panels $750/kW, wind $1,300/kW, batteries $120/kWh.
- **Our guesses, without a source:** $400/kW for grid work; $600/kW for backup plants beyond the 2 GW that exist; electric transport needs 30% of the fuel's energy, factory heat 80%, cooking 62%; the shape of demand over the day; fuel use grows 2% a year.
- **Left out:** vehicles, stoves and boilers, interest, land, and fuel for foreign ships and planes.

Written by Claude, directed by Taranga.
