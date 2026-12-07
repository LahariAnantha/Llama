# Data and Content Licenses
 
This repository contains three kinds of material, each under its own terms.
 
| Material | Location | License |
|---|---|---|
| Source code | `scripts/` | MIT License (see `LICENSE`) |
| Original (raw) datasets | `data/raw/` | U.S. Government works, public domain (see below) |
| Derived datasets, figures, and documentation | `data/processed/`, `figures/`, `*.md` | Creative Commons Attribution 4.0 International (CC BY 4.0) |
 
## Original datasets (`data/raw/`)
 
All three source datasets were produced by U.S. federal statistical agencies. Works of the
U.S. Government are not subject to copyright in the United States (17 U.S.C. § 105), so the
raw files are in the public domain. The agencies ask that they be cited as the source.
 
| File | Series | Producer | Accessed via | Required attribution |
|---|---|---|---|---|
| `cpi.csv` | Consumer Price Index for All Urban Consumers: All Items in U.S. City Average (CPIAUCSL) | U.S. Bureau of Labor Statistics | FRED, Federal Reserve Bank of St. Louis | Cite BLS as the source and note that the data were retrieved from FRED. Use is also subject to the [FRED Terms of Use](https://fred.stlouisfed.org/legal/). CPIAUCSL carries no third-party copyright notice on FRED. |
| `mrts.csv` | Monthly Retail Trade Survey (MRTS), Census Economic Indicators Time Series API | U.S. Census Bureau | `api.census.gov/data/timeseries/eits/mrts` | Cite the U.S. Census Bureau. Use of the API is subject to the [Census API Terms of Service](https://www.census.gov/data/developers/terms-of-service.html). |
| `unemployment.json` | Civilian Unemployment Rate (LNS14000000), Current Population Survey | U.S. Bureau of Labor Statistics | BLS Public Data API v2 | Cite BLS as the source. See [BLS copyright information](https://www.bls.gov/opub/copyright-information.htm). |
 
Citations:
 
- U.S. Bureau of Labor Statistics, *Consumer Price Index for All Urban Consumers: All Items in U.S. City Average* [CPIAUCSL], retrieved from FRED, Federal Reserve Bank of St. Louis; https://fred.stlouisfed.org/series/CPIAUCSL.
- U.S. Census Bureau, "Monthly Retail Trade Survey," Economic Indicators Time Series, <https://api.census.gov/data/timeseries/eits/mrts>.
- U.S. Bureau of Labor Statistics, *Labor Force Statistics from the Current Population Survey: Unemployment Rate* (LNS14000000), <https://data.bls.gov/timeseries/LNS14000000>.
 
Use of these data does not imply endorsement of this project by BLS, the Census Bureau, or the
Federal Reserve Bank of St. Louis.
 
## Derived datasets, figures, and documentation
 
The cleaned and integrated datasets in `data/processed/`, the figures in `figures/`, and the
project documentation are © 2026 Lahari Anantha, Anjali Penamutcha,
Ananya Kavatekar, and Mihika Johar, and are licensed under the
[Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/).
 
You may share and adapt them for any purpose, provided you credit the creators, link to the
license, and indicate whether changes were made. When reusing the derived data, please also
cite the original government sources listed above
