Historical estimates of the fuel cost of artificial light: 25 US benchmarks from 1800 to 1992, plus five UK benchmarks for lighting prices and use from 1800 to 2000. A frozen snapshot transcribed from two economic-history studies.

## What stands out

- **The work needed to buy a fixed amount of light fell about 45,000-fold.** Nordhaus's US reconstruction puts 1,000 lumen-hours at 5.4 hours of work in 1800, against 0.43 seconds in 1992. The final point uses a compact fluorescent lamp; the 1990 filament-lamp point cost 2.2 seconds.
- **Light got cheaper much faster than fuel.** In Fouquet and Pearson's UK reconstruction, the real price of lighting fuel fell roughly sixfold between 1800 and 2000. The fuel cost of a fixed amount of light fell 3,900-fold.
- **People used much more light.** Estimated UK lighting consumption per person rose from 3,200 lumen-hours a year in 1800 to about 21 million in 2000, roughly 6,600 times as much.

## Stories from this data

- [Did the light bulb make light cheap?](https://datahub.io/blog/how-light-got-cheap): In 1800 an American worked five hours for the light a bulb gives in an hour; by 1992, under half a second.

## Data

| File | Coverage | Measures |
|---|---|---|
| `data/nordhaus-light-prices.csv` | United States, 25 irregular benchmarks, 1800–1992 | Nominal and inflation-adjusted fuel cost in cents per 1,000 lumen-hours; hours of work needed to earn that fuel cost. |
| `data/fouquet-pearson-uk-lighting.csv` | United Kingdom, five half-century benchmarks, 1800–2000 | Lighting-fuel price, price of light and annual lighting consumption per person. |

A lumen measures visible light output. A lumen-hour is that output sustained for an hour: 1,000 lumen-hours could be a 1,000-lumen lamp operating for an hour. It does not specify reading conditions, a room size or a particular bulb's wattage. Full field definitions and units are in `datapackage.json`.

## Coverage and limits

- These are historical reconstructions, not modern household bills. The US series ends in 1992; the UK series ends in 2000. Neither is extended to today.
- Both price calculations cover marginal fuel or electricity cost. They exclude lamp and fixture purchases, labour to operate or maintain them, and health and environmental costs.
- Nordhaus estimates a frontier-technology price, assuming adoption of efficient available devices. It does not measure the equipment or electricity access of every household. His wage series change with the available historical evidence; they do not represent one unchanged occupation throughout the period.
- The 1990 and 1992 US points use different lamp technologies. Their difference must not be described as a two-year fall in the price of an unchanged lamp.
- Nordhaus's Table 1.4, columns (1), (2) and (4), is transcribed as printed. Some figures in his detailed Table 1.6 have different precision or values; we do not mix the tables. The date is **1818** in the published chapter, not 1816 as in an earlier working-paper table.
- UK values come from the rounded level columns of Table 3, not its separately printed indices. The 6,640.625-fold consumption ratio calculated from those levels differs slightly from the table's printed index of 6,566 and the abstract's rounded 6,500. Treat the size of the change as approximate.
- The UK price series uses a model of gradual technology adoption. It must not be joined to the US frontier series as one continuous or cross-country-comparable series. UK consumption includes lighting outside homes.
- Historical input data are sparse, especially early on. The source authors advise comparing long-run changes rather than fine year-to-year movements. Connecting benchmark points does not add annual observations. Neither dataset isolates the effect of prices on demand.

## Source and licence

William D. Nordhaus (1996), [*Do Real-Output and Real-Wage Measures Capture Reality? The History of Lighting Suggests Not*](https://www.nber.org/system/files/chapters/c6064/c6064.pdf), in *The Economics of New Goods*, Table 1.4. The [retrieved scan](https://lucept.com/wp-content/uploads/2014/11/william-nordhaus-the-cost-of-light.pdf) contains the table on PDF pages 19 and 21, with the method on printed pages 45 and 48–52.

Roger Fouquet and Peter J. G. Pearson (2006), [*Seven Centuries of Energy Services: The Price and Use of Light in the United Kingdom (1300–2000)*](https://doi.org/10.5547/ISSN0195-6574-EJ-Vol27-No1-8), *The Energy Journal* 27(1), Table 3, printed page 168. [Research record](https://www.lse.ac.uk/granthaminstitute/publication/seven-centuries-of-energy-services-the-price-and-use-of-lighting-in-the-united-kingdom-1300-2000/) · [retrieved article](https://www.csbg.ca/BofD/2006%20Fouquet%20-%207%20Centuries%20Light%20Energy.pdf).

Retrieved 10 December 2026. **CC0 1.0 applies to this factual transcription and original dataset packaging.** It does not relicense the papers: the Fouquet–Pearson article states copyright ©2006 IAEE, all rights reserved; the Nordhaus chapter is a copyrighted book chapter, with no open-content licence asserted here. We distribute numerical facts in our own machine-readable arrangement, not the source PDFs or their text and layout. Please credit both research teams. The original source documents are linked above; [Provenance](https://github.com/datasets/price-of-light-labour-hours/blob/main/PROVENANCE.md) records retrieval and transcription details.

## Upkeep

This is a **frozen snapshot**, dated 10 December 2026. There is no scheduled refresh: a newer paper or a correction requires a separately reviewed update. Run `python3 scripts/build.py` to reproduce the CSVs and headline calculations from the committed, hash-checked transcriptions in `archive/`. The check-on-push workflow validates the package and its data; a second-agent numerical check is required before initial publication.
