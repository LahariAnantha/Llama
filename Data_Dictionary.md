
# Data Dictionary 
## 1. Consumer Prie Index (CPI) Dataset 

**Source:** [Federal Reserve Economic Data (FRED)](https://fred.stlouisfed.org/series/CPIAUCSL)  
**Series:** `CPIAUCSL`   
**Cleaned File:** `data/processed/cpi_clean.csv` 
The CPI dataset measures the average change over time in the prices paid by urban consumers for a representative basket of consumer goods and services.

| Variable | Description | Data Type | Unit / Format |
|---|---|---|---|
| `observation_date` | Original reporting date associated with the CPI observation. | Date | `YYYY-MM-DD` |
| `CPIAUCSL` | Original Consumer Price Index for All Urban Consumers, All Items, U.S. City Average. | Numeric | Index value |
| `date` | Standardized monthly reporting date, renamed from `observation_date`. | Datetime | `YYYY-MM-DD` |
| `cpi` | Cleaned CPI value, renamed from `CPIAUCSL`. | Numeric | Index value |

## 2. Monthly Retail Trade Survey (MRTS) Dataset 
**Source:** [U.S. Census Bureau – Monthly Retail Trade Survey](https://www.census.gov/retail/index.html)  
**Selected Category:** `44X72` – Retail Trade and Food Services  
**Selected Measure:** `SM` – Monthly Sales  
**Cleaned File:** `data/processed/retail_clean.csv`

The MRTS dataset provides monthly retail sales information across multiple retail categories and statistical measures. This project focuses on seasonally adjusted monthly sales for Retail Trade and Food Services.

| Variable | Description | Data Type | Unit / Format |
|---|---|---|---|
| `data_type_code` | Identifies the statistical measure reported. The project selects `SM` for monthly sales. | String | Categorical code |
| `category_code` | Identifies the retail industry or category. The project selects `44X72` for Retail Trade and Food Services. | String | Categorical code |
| `seasonally_adj` | Indicates whether the reported value is seasonally adjusted. The project retains `yes` observations. | String | Yes/No |
| `error_data` | Identifies whether the record represents an error statistic. The project retains `no` observations. | String | Yes/No |
| `time` | Original reporting period for the retail sales observation. | String | `YYYY-MM` |
| `cell_value` | Original reported statistical value for the selected retail sales observation. | Numeric / String | Millions of dollars |
| `date` | Standardized monthly reporting date, converted from `time`. | Datetime | `YYYY-MM-DD` |
| `sales_millions` | Cleaned monthly retail and food services sales value, renamed from `cell_value`. | Numeric | Millions of dollars |

## 3. Civilian Unemployment Rate Dataset

**Source:** [U.S. Bureau of Labor Statistics (BLS)](https://www.bls.gov/cps/)  
**Series:** `LNS14000000`  
**Cleaned File:** `data/processed/unemployment_clean.csv`

The unemployment dataset contains the monthly civilian unemployment rate obtained from the Bureau of Labor Statistics.

| Variable | Description | Data Type | Unit / Format |
|---|---|---|---|
| `seriesID` | Identifies the BLS economic time series. The project extracts the `LNS14000000` civilian unemployment rate series. | String | Series identifier |
| `year` | Calendar year associated with the unemployment observation. | Integer | `YYYY` |
| `period` | Identifies the reporting month using BLS period codes M01 through M12. | String | Monthly code |
| `value` | Original reported civilian unemployment rate. | Numeric / String | Percentage |
| `date` | Standardized monthly reporting date constructed from the year and period fields. | Datetime | `YYYY-MM-DD` |
| `unemployment_rate` | Cleaned civilian unemployment rate, converted from the original `value` field. | Numeric | Percent (%) |
