# The Other Gender Gap

In 152 of 203 economies, the female gross tertiary enrollment rate exceeds the male rate. The [gender parity index (GPI)](https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SE.ENR.TERT.FM.ZS) divides the female rate by the male rate. Each uses its own reference population, so a GPI above one need not mean more women enrolled.

The median GPI is 1.218. Giving each economy equal weight yields a mean of 1.136. Weighting by total population lowers the mean to 1.063. This averages economy-level ratios and cannot tell us the ratio of pooled rates.

### Distribution
![](figs/fig1_distribution.png)

The latest observations in this snapshot span 1982–2025. Three-quarters (75%) exceed one. Among economies reporting in 2020 or later, 127 of 151 (84%) exceed one. The samples differ.

### By Region
![](figs/fig2_regions.png)

North America (1.314) has the highest population-weighted mean, ahead of Latin America and the Caribbean (1.250). Sub-Saharan Africa has the lowest (0.756).

### By Income Group
![](figs/fig3_income.png)

The population-weighted mean rises across the four income groups from 0.666 to 1.200. Two economies lack an income classification.

### Large Countries
![](figs/fig4_big_countries.png)

Among the eight high-income economies with at least 50 million people, only Japan and South Korea have GPI below one. Both observations are from 2023.

### Historical Trends
![](figs/fig5_historical.png)

Across seven five-year snapshots, the share above one rose from 8/23 (35%) around 1990 to 15/23 (65%) around 2020. The bars give each economy one vote. Each has an observation within two years of every target year. We use the closest year and prefer the later year on ties.

The black curve smooths 4,104 observations from 168 economies with at least ten years of data using local regression (LOWESS). Coverage varies by year. Lines connect observations across gaps.

### Education and Labor Force Participation
![](figs/fig6_gpi_vs_lfpr.png)

Iran and Algeria each have a GPI above one and a recorded female labor force participation rate of 14%. The saved comparison lacks observation dates. These measures may come from different years. [Labor force participation](https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SL.TLF.CACT.FE.ZS) includes employed and unemployed women ages 15 and older and tells us little about graduates’ employment.

## Data

**Sources:**

| Indicator | World Bank Code | Description |
|:---|:---|:---|
| Tertiary GPI | `SE.ENR.TERT.FM.ZS` | Ratio of female to male gross tertiary enrollment rates |
| Female LFPR | `SL.TLF.CACT.FE.ZS` | Female labor force participation rate (%, 15+, ILO modeled) |
| Population | `SP.POP.TOTL` | Total population |

All data from the [World Bank Open Data](https://data.worldbank.org/) platform, sourced from UNESCO Institute for Statistics (education) and ILO (labor force). CC BY 4.0.

**Files:**

| File | Description |
|:---|:---|
| `data/gpi_tertiary_enrollment.csv` | Cross-section: 203 economies, most recent GPI, region, income group, population |
| `data/gpi_historical.csv` | Panel: 197 economies with two or more observations (1970–2025), from World Bank API |
| `data/gpi_vs_lfpr.csv` | Cross-section: GPI + female LFPR for 59 selected economies with manually chosen highlights |

To refresh the data from the World Bank API:

```bash
python scripts/01_fetch_data.py    # GPI cross-section
python scripts/01b_fetch_historical.py  # Historical panel (all years)
python scripts/02_fetch_lfpr.py    # Female LFPR
```

No API key required. The cross-section fetches the latest nonmissing GPI and population independently. The labor script keeps the selected economies and highlights, joins GPI from the local cross-section and records both GPI and labor years on refresh. It uses the most recent nonmissing labor observation per economy. The captions describe the committed snapshot. Run scripts 03 and 04 directly to reproduce it offline, since Make targets fetch fresh data.

## Analysis

```bash
python scripts/03_analyze.py
```

Prints summary statistics, region and income decompositions, extremes, reversal analysis, and a big-country table. Exports `data/gpi_viz_data.json`.

## Figures

```bash
python scripts/04_make_figures.py
```

Generates six figures in `figs/`:

| Figure | Description |
|:---|:---|
| `fig1_distribution.png` | Histogram + population-scaled strip chart |
| `fig2_regions.png` | Population-weighted mean GPI by region |
| `fig3_income.png` | Population-weighted mean GPI by income group |
| `fig4_big_countries.png` | GPI dot plot for countries with pop ≥ 50M |
| `fig5_historical.png` | Country trajectories 1970–2025 + share above parity over time |
| `fig6_gpi_vs_lfpr.png` | GPI vs. female labor force participation rate scatter |

## Repo structure

```
.
├── readme.md
├── requirements.txt
├── Makefile
├── data/
│   ├── gpi_tertiary_enrollment.csv
│   ├── gpi_historical.csv
│   └── gpi_vs_lfpr.csv
├── figs/
│   ├── fig1_distribution.png
│   ├── fig2_regions.png
│   ├── fig3_income.png
│   ├── fig4_big_countries.png
│   ├── fig5_historical.png
│   └── fig6_gpi_vs_lfpr.png
└── scripts/
    ├── 01_fetch_data.py       # Pull fresh GPI cross-section from World Bank API
    ├── 01b_fetch_historical.py # Pull full historical panel (all years) from World Bank API
    ├── 02_fetch_lfpr.py       # Update GPI and female LFPR in gpi_vs_lfpr.csv from World Bank API
    ├── 03_analyze.py          # Summary statistics and decompositions
    └── 04_make_figures.py     # Generate all 6 figures
```

## Quick start

```bash
pip install -r requirements.txt
make all
```

Or run individual steps:

```bash
make data      # Fetch data from World Bank API
make analyze   # Run analysis
make figures   # Generate figures
make clean     # Remove generated files
```

## Key findings

- Three-quarters of the economies in the snapshot have GPI above one.
- The share rose in the smaller historical sample from about one-third to about two-thirds.
- The population-weighted mean is lower than the equal-weight mean and rises with income group.

## Requirements

```
pip install -r requirements.txt
```

Python 3.9+. `01_fetch_data.py` and `03_analyze.py` use only the standard library. `04_make_figures.py` needs `matplotlib`, `numpy`, and `statsmodels`.

## License

Code: MIT. Data: World Bank [Terms of Use](https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets) (CC BY 4.0).
