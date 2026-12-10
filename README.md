# Llama - Connecting Economic Indicators to Consumer Spending Patterns

Group Llama for the IS 477 Final Group Project.

**Team Members:**
- Ananya Kavatekar
- Anjali Penamutcha
- Lahari Anantha
- Mihika Johar

## Summary

About two – thirds of the US economic activity is made up by consumer spending, so what drives it matters to households, businesses, and policymakers largely. The two main factors that affect this are: prices and unemployment. A rise in prices leads to purchasing power decreasing, and unemployment reduces household income – both of which adversely affect a consumer’s willingness and ability to spend. Research in the past has tried to tackle the same question with a lot of room left for further analysis. Bachmann et al. (2012) found that higher inflation expectations do not necessarily make consumers more willing to buy durable goods in advance, and Ganong and Noel (2019) examined how household spending responds to unemployment, especially when unemployment benefits expire. We wanted to see how these relationships compare to more recent national statistics.

Which is why our research mainly is trying to answer the following question :

How are the inflation rate and the unemployment rate associated with changes in consumer spending in the food and retail categories in the United States?

For the datasets we looked at three US time series datasets :

1. Firstly we used the Consumer Price Index for All Urban Consumers, CPIAUCSL (FRED), stored in data/raw/cpi.csv. It is our measure of consumer prices.

2. Next we used Monthly Retail Trade Survey, MRTS (U.S. Census Bureau), stored in data/raw/mrts.csv. It is our measure of consumer spending, using seasonally adjusted for retail and food services sales.

3. Lastly we evaluted Civilian unemployment rate, LNS14000000 (U.S. Bureau of Labor Statistics), stored in data/raw/unemployment.json. It is our measure of labor market conditions and the unemployment rate in the country

We used the DataONE Data Life Cycle Model to manage our information. The workflow is a set of single-purpose Python scripts run in order by scripts/run_all.py. Firstly they acquire each dataset programmatically, and then it is verified against a SHA-256 checksum, thereafter they profile its quality, clean and standardize it, join the three series on a shared monthly date, and then compute statistics and figures to further analyze the trends. Original files in data/raw/ are never modified. Each cleaning action we took is recorded in the cleaning_log.md, and the quality assessment is in data_quality.md both of which are present in our github repository. The October 2025 values were unavailable in both the CPI and unemployment data. Therefore, we removed that month instead of estimating it, which left 11 complete months of 2025 in the integrated dataset (data/processed/integrated.csv).

After evaluating those 11 months, we came to the following findings :-

•	CPI averaged 321.96 (range 318.96 to 326.03)

•	The unemployment rate averaged 4.26% (range 4.0% to 4.5%), 

•	Seasonally adjusted retail and food services sales averaged about $695.4 billion per month (range $683.8 billion to $706.3 billion) 

All our three indicators were positively correlated. CPI and retail sales had the strongest relationship (r = 0.88), and unemployment and retail sales were also positively correlated (r = 0.73). Both CPI and retail sales increased as the year progressed, exception being the dip in sales during February and May. These figures our present in the findings section of our work. The positive correlation between unemployment and retail sales is unexpected, since higher unemployment is generally associated with weaker spending, this gives the need for more detailed research towards this relation. Because the sample we use is covering only 11 months, we cannot rule out the chance that both series simply trended upward during 2025, so we are not interpreting this result as evidence of a true postitive correlation.

As for our limitations, we are concerned about a few things. These results are primarily exploratory, and should not be generalized for the entire population. The MRTS series we are using covers only 2025, so every result / conclusion is based on 11 observations, and the correlations describe associations in this sample, not causes. Moreover, CPI measures the price level for urban consumers, not the trends for all households, hence it’s hard to generalize these findings to a rural area. To make our analysis better suited, we could extend the time range, analyze percentage changes instead of levels, and add variables such as interest rates and household income to catch for outliers and external factors 


# Data Profile

For our datasets, we used three public U.S. government time series, all published monthly and retrieved programmatically by [scripts/acquire_data.py](scripts/acquire_data.py). The raw files are stored in [data/raw/](data/raw/). Their SHA-256 checksums are in data/checksums/ and are verified by scripts/verify_integrity.py. All three files used passed the verification. The detailed breakdown of our data profiles is given below : 

### 1.	Consumer Price Index for All Urban Consumers (CPIAUCSL)
- Source: Federal Reserve Bank of St. Louis (FRED, https://fred.stlouisfed.org/series/CPIAUCSL), republishing data from the U.S. Bureau of Labor Statistics.
- File: [data/raw/cpi.csv](data/raw/cpi.csv). Its checksum file is [data/checksums/cpi.sha256](data/checksums/cpi.sha256).
- Structure: 957 rows and 2 columns. observation_date is the month (YYYY-MM-DD), and CPIAUCSL is the index value (float; 1982-1984 = 100; seasonally adjusted)
- Content: This dataset showcases the weighted average change in prices paid by urban consumers for a basket of goods and services. We using it as our inflation indicator - it measures the price levels, not the direct inflation rate.
- Key characetristics: One missing value (October 2025). No duplicate rows or dates.

### 2. Monthly Retail Trade Survey (MRTS)
- Source: U.S. Census Bureau (Monthly Retail Trade, https://www.census.gov/retail/data.html), retrieved through the Census Bureau API. The API requires a free key, supplied through the CENSUS_API_KEY environment variable and not stored in the repository.
- File: [data/raw/mrts.csv](data/raw/mrts.csv). Its checksum file is [data/checksums/mrts.sha256](data/checksums/mrts.sha256).
- Structure: 6,660 records in long format with 7 columns and no null values. The columns are data_type_code (the measure, 10 unique values), time_slot_id, seasonally_adj (yes/no), category_code (retail category, 64 unique values), time (month), error_data (yes/no, marks error statistics), and cell_value (the value).
- Coverage: January to December 2025.
-  Content: Each row in the dataset is a combination of measures, categories, adjustment status, and months. The file holds monthly sales, percentage changes, and error statistics. We use only monthly sales for retail trade and food services, while excluding error statistics. This combination of selection gives 12 monthly values in millions of dollars and is our measure of consumer spending.
- Key characteristics: cell_value has 6,200 numeric values, 444 (S) values, and 16 Z values. The (S) and Z codes are Census special values, and 544 numeric values are negative. Negative values are valid for some measures, such as percentage changes, so we did not treat them as errors. No duplicate rows were found.

### 3. Civilian Unemployment Rate (LNS14000000)
- Source: U.S. Bureau of Labor Statistics (Current Population Survey, https://www.bls.gov/cps/), retrieved through the BLS Public Data API.
- File: [data/raw/unemployment.json](data/raw/unemployment.json). Its checksum file is [data/checksums/unemployment.sha256](data/checksums/unemployment.sha256).(0684e2b33eb5cdc53cea3c5ac8579bad35bfa8586db61ec869050120e6976233).
- Structure: A nested JSON API response containing one series. Each monthly entry has year, period (M01 to M12), and value. The API returns entries from newest to oldest.
- Coverage: 33 monthly observations, January 2024 to September 2026.
- Content: The seasonally adjusted percentage unemployment in the American market ( labor force over the age of 16; we use this for the labor market ( unemployment ) factor of our analysis .
- Key characteristics: The October 2025 value is "-" rather than a number. We treat it as unavailable. A "latest" field in the response is null for most entries, which is a normal API metadata and not missing data.

### Cleaned and integrated data

The cleaning script scripts/clean_data.py produces data/processed/cpi_clean.csv (956 rows), data/processed/retail_clean.csv (12 rows), and data/processed/unemployment_clean.csv (32 rows). scripts/integrate_data.py joins them on month into data/processed/integrated.csv (11 rows; columns date, cpi, unemployment_rate, sales_millions). The structure and join are described in integration_schema.md, and the variables are defined in the data dictionary (data_dictionary.md).

### How the datasets relate to our research question? 

Our main question wants to analyze how inflation and unemployment effect consumer spending. Each dataset measures one factor: CPI for prices, MRTS sales for spending, and the unemployment rate for current labor market conditions. All these datasets are national, monthly, and seasonally adjusted, so they can be connected together one-to-one on the month with an inner join. However, the 3 datasetes cover very different periods, such as the MRTS part, which only covers 2025. The integrated dataset therefore spans 2025 only, minus the month missing from CPI and unemployment. We have discussed this further under data quality. 

### Ethical and legal constraints

Privacy: All three datasets are aggregate national statistics. They contain no personal, household, or business-level records, so there are no privacy or human-subjects concerns that we need to navigate for this project.

Licensing and reuse: All our datasets carry data that are produced by U.S. federal agencies, and U.S. government, therefore they generally do not carry copy rights, so we redistribute the raw files in our repository and cite each source.

•	FRED (https://fred.stlouisfed.org/legal)
•	the BLS API (https://www.bls.gov/developers/api_faqs.htm)
•	The Census API (https://www.census.gov/data/developers/about/terms-of-service.html)

All the datasets, also publish their terms of use, which we reviewed before starting our project. We diligently followed them, and also included the requirement to attribute the source.

API access: The Census API requires a personal key. We haven’t committed this to our repository, instead we have our raw files are included over there, so the downstream workflow can be rerun without a set key

Responsible interpretation: The CPI only represents urban consumers; therefore, it is not a good generalization and may not reflect rural households - national aggregates cannot show individual or regional behavior, since they classify a country as a whole. Moreover, the MRTS dataset showcases  dollars spent and not the actual quantities, so higher sales can also be an effect of higher prices. Our analysis shows associations only, and we made it a point to avoid causal claims (as seen in our ProjectPlan.md).

## Data Quality

All raw data was assessed using the scripts/profile_data.py, and all results have been recorded in data_quality.md. All steps taken in the subsequent data cleaning were recorded in the cleaning_log.md, and all steps taken to combine the three datasets together, and the subsequent checks for completeness and duplicates of the newly integrated datasets, have been recorded in the Data Cleaning section of this repository. They can also be run using scripts/integrate_data.py. 

### Accuracy 

All three created dataset files are correct copies of the originally downloaded files, since they all passed the SHA-256 verification (scripts/verify_integrity.py). All individual values were not verified against an external survey or other source in the profile for the respective official source, which we assumed to be correct. We only implemented internal/semantic checks to verify the accuracy of the data. 

CPI: All the dates included were valid and no CPI value was negative.

Unemployment: Available values were numeric and in a plausible range. We eliminated October 2025 from our study since it contained "-," which we read as unavailable rather than a negative rate - this is why we have 11 months. 

MRTS: cell_value held 6,200 numeric values, 444 (S) values, and 16 Z values. These are not mistakes, but rather specific codes supplied by the source. The 544 negative values will be meaningful for some measures, such as percentage changes and serious drops in sales. We therefore filtered them by measure and category before drawing any conclusions. All 12 retail sales values included in our analysis were numeric and positive.

Interpretation limits: CPI includes an index of only urban consumers' prices (cannot be a right generalization to the rural communities ) , and MRTS measures dollars spent rather than quantities ( an increase could be a result of higher prices ).

### Completeness

CPI has 957 records and 1 missing value (October 2025), with no missing months otherwise. MRTS has 6,660 records and 0 nulls across its 7 columns, however 460 values are special codes (444 of them (S), 16 of them (Z)). Unemployment has 33 records and 1 missing value (October 2025, "-"); its "latest" field is null by design.

Only 12 of the 6,660 MRTS records match our question, because the rest are other measures, dates and categories, which are not missing data. October 2025 is missing from both CPI and unemployment. Instead of estimating a value for it, we went ahead and dropped it from our data, so the integrated dataset has 11 of the 12 months in 2025. After integrating the datasets, our checks found 0 missing values and 0 duplicates. However, losing one month mattered to our analysis because the sample is already small, dropping October further cuts the observations by about 8%.

### Timeliness

CPI covers January 1947 to September 2026 and the unemployment dataset covers January 2024 to September 2026 - both have theirs latest observations in September 2026. The MRTS extract we retrieved covers January to December 2025, with its latest observation in December 2025.

All three series are published monthly, and CPI and unemployment include recent observations. The MRTS extract is the limiting source, since it ends in December 2025. Therefore, since we want to analyse all three datasets, we can only use 2025. Additionally, we cannot use CPI's history before 2025 or the unemployment data from 2024 and 2026. Our data is recent enough for an exploratory look at 2025, but not enough to support a conclusive idea about long-run trends.

We had to standardize the three data sources since they had very different structures and APIs. We had a CSV file with CPI data, a long-format Census API table with MRTS data, and nested JSON answers for unemployment statistics. The date formats and field names also differed: time for MRTS, observation_date for CPI, year and period for the unemployment statistics. In order to ease integration, we created a single date column in YYYY-MM-DD format, using the first day of each month. Also, the MRTS API returns the series in sorted order, whereas the unemployment API returns the items in newest to oldest order. After cleaning, we put all the three data sets in chronological order. In terms of data formats, MRTS values contained a combination of special codes and numbers, whereas BLS values were initially kept as strings. To facilitate analysis, we transformed these data into numeric kinds. There were no invalid values in the categorical fields seasonally_adj and error_data, and neither field had any invalid entries. Additionally, seasonal adjustment was consistent: only seasonally adjusted MRTS records were kept in order to provide fair comparisons, while CPIAUCSL and LNS14000000 are seasonally adjusted. None of the three datasets had duplicate rows or observations. Lastly, we used correlation rather than direct value comparison to compare the variables because the datasets use various units of measurement: index points for CPI, millions of dollars for MRTS, and percentages for unemployment.

After cleaning, each of our datasets has one row per month and a shared date key, so the datasets could be joined one-to-one. The remaining issues are the short overlapping period and the single missing month.

# Repository Structure and File Naming Conventions

## 1. Repository Overview

This repository contains the datasets, Python scripts, and documentation for our project investigating the relationship between inflation, unemployment, and consumer spending in the United States.

The project uses three publicly available economic datasets:

- **FRED Consumer Price Index (CPIAUCSL):** Monthly Consumer Price Index data used to measure changes in consumer prices.
- **U.S. Census Monthly Retail Trade Survey (MRTS):** Monthly retail and food services sales estimates used to measure consumer spending.
- **Bureau of Labor Statistics (LNS14000000):** Monthly civilian unemployment rates used to measure labor market conditions.

The repository is organized to support reproducibility, data quality assessment, cleaning, integration, and analysis.

## 2. Repository Structure

## Repository Structure

```text
Llama/
├── data/
│   ├── raw/
│   │   ├── cpi.csv
│   │   ├── mrts.csv
│   │   └── unemployment.json
│   ├── checksums/
│   │   ├── cpi.sha256
│   │   ├── mrts.sha256
│   │   └── unemployment.sha256
│   └── processed/
│       ├── change_correlations.csv
│       ├── change_summary_statistics.csv
│       ├── correlations.csv
│       ├── cpi_clean.csv
│       ├── derived_analysis.csv
│       ├── integrated.csv
│       ├── retail_clean.csv
│       ├── summary_statistics.csv
│       └── unemployment_clean.csv
├── figures/
│   ├── cpi_vs_sales.png
│   ├── derived_economic_trends.png
│   ├── inflation_vs_real_sales.png
│   ├── monthly_metric_trends.png
│   └── unemployment_vs_real_sales.png
├── scripts/
│   ├── acquire_data.py
│   ├── verify_integrity.py
│   ├── profile_data.py
│   ├── clean_data.py
│   ├── integrate_data.py
│   ├── initial_analysis.py
│   ├── initial_visualization.py
│   └── run_all.py
├── Data_Dictionary.md
├── Data_License.md
├── ProjectPlan.md
├── README.md
├── StatusReport.md
├── cleaning_log.md
├── data_quality.md
├── dataset_research
├── integration_schema.md
├── metadata.json
├── requirements.txt
├── team_dynamics.md
└── team_members.md
```

## 3. Directory Descriptions

### `data/raw/` — Original Datasets

Contains the original datasets downloaded from the three government data sources. These files are preserved without modification to maintain traceability and support data integrity verification.

- **`cpi.csv`:** Original Consumer Price Index observations from FRED.
- **`mrts.csv`:** Original Census MRTS dataset containing multiple retail categories and statistical measures.
- **`unemployment.json`:** Original BLS unemployment API response.

### `data/processed/` — Cleaned and Integrated Datasets

Contains datasets generated by the cleaning and integration scripts.

- **`cpi_clean.csv`:** CPI data with standardized dates and numeric values, with invalid or missing observations excluded.
- **`retail_clean.csv`:** Seasonally adjusted monthly retail and food services sales for the selected category.
- **`unemployment_clean.csv`:** Monthly unemployment rates with standardized dates and valid numeric observations.
- **`integrated.csv`:** Combined dataset containing CPI, retail sales, and unemployment observations joined by month.
- **`summary_statistics.csv`:** Descriptive statistics for CPI, unemployment rates, and retail sales.
- **`correlations.csv`:** Pearson correlation matrix for the three economic metrics.

### `scripts/` — Data Processing Scripts

Contains the Python scripts responsible for the data pipeline.

| Script | Description |
|---|---|
| `acquire_data.py` | Downloads the original datasets from their respective government sources. |
| `verify_integrity.py` | Performs integrity checks to verify downloaded data files. |
| `profile_data.py` | Profiles datasets to identify missing values, duplicates, inconsistencies, and other potential data quality issues. |
| `clean_data.py` | Cleans and standardizes the three datasets, validates observations, and saves processed CSV files. |
| `integrate_data.py` | Joins the three cleaned datasets using the common monthly date attribute. |

| `initial_analysis.py` | Calculates descriptive statistics and Pearson correlations, saving the results as CSV files. |
| `initial_visualization.py` | Generates the CPI vs. retail sales scatterplot and monthly metric trend visualization. |
| `run_all.py` | Executes the profiling, cleaning, integration, analysis, and visualization scripts in sequence. |



### `data/checksums/` — Raw Data Checksums

Contains the SHA-256 checksum files for the three original datasets.

### `figures/` — Visualizations

Contains the scatterplot and monthly trends visualization generated by `initial_visualization.py`.


## 4. Documentation Files

| File | Purpose |
|---|---|
| `ProjectPlan.md` | Documents the research question, datasets, methodology, constraints, and project timeline. |
| `data_quality.md` | Records data profiling and initial assessments of accuracy, completeness, timeliness, and consistency. |
| `cleaning_log.md` | Documents the cleaning operations performed, identified quality issues, and resulting improvements. |
| `integration_schema.md` | Describes the structure of the datasets, their shared attributes, and the integration methodology. |
| `team_members.md` | Identifies project team members. |
| `team dynamics.md` | Documents team collaboration and organization. |
| `README.md` | Provides an overview of the project, repository organization, and instructions for running the workflow. |
| `requirements.txt` | Lists the Python dependencies required to reproduce the workflow. |

## 5. File Naming Conventions

To maintain consistency and readability across the repository, the following naming conventions are used:

- **Python scripts:** Lowercase snake_case names describing their purpose, such as `clean_data.py` and `integrate_data.py`.
- **Raw datasets:** Descriptive names reflecting the original source or dataset, such as `cpi.csv`, `mrts.csv`, and `unemployment.json`.
- **Processed datasets:** Lowercase names with the suffix `_clean.csv` to distinguish them from the original files.
- **Column names:** Lowercase snake_case, such as `sales_millions` and `unemployment_rate`.
- **Date values:** Standardized to `YYYY-MM-DD`, with the first day of the month representing each monthly observation.
- **Documentation:** Markdown files (`.md`) containing descriptive titles and structured headings.

## 6. Data Organization and Integration

The project uses Python and pandas rather than a relational database because the three datasets consist of relatively small, structured monthly time series.

The common integration attribute is `date`, which allows the datasets to be joined using a one-to-one relationship between monthly observations.

The retail dataset currently covers January through December 2025. Therefore, the integration focuses on months within this period that also contain valid CPI and unemployment observations.

The resulting integrated dataset is stored as a CSV file for subsequent statistical analysis and visualization.

## 7. Reproducibility

The project follows modular design with numerous Python scripts that together form a comprehensive workflow for raw data processing, cleaning, profiling, integrating, analyzing, and visualizing. Beyond this there is documentation on the various processing scripts to maintain transparency in the operations conducted on the data and their impacts to ensure that the work is reproducible.

### Setup 

The project requires Python3 and the dependencies are listed in the `requirements.txt`. 

For usage, clone the repository, navigate to the main project folder and install the dependencies with the following command: 

``` bash
python3 -m pip install -r requirements.txt
```

### Running the Data Workflow

The entire workflow for data cleaning, validating, integrating, analyzing, and visualizing can be executed with a single command from the root of the repository with the following command: 

```bash
python3 scripts/run_all.py
```

This will execute the scripts in the order intended for processing from raw data through to the analysis and visualization stage. If the scripts encounter errors at any stage, the process will halt. Once the workflow has executed successfully the message `Workflow completed successfully!` will be printed.

The intended automated workflow follows these stages:

1. Acquire original datasets.
2. Verify data integrity.
3. Profile datasets and assess data quality.
4. Clean and standardize source data.
5. Integrate datasets using the common monthly date.
6. Leverage the integrated dataset for analysis and visualization.

The processed datasets can be regenerated without modifying the original source files.

### Running the Workflow Individually

If instead it is desired or required to run each script independently. They must be done so in the following order with the following command: 

```bash
python3 scripts/acquire_data.py
python3 scripts/verify_integrity.py
python3 scripts/profile_data.py
python3 scripts/clean_data.py
python3 scripts/integrate_data.py
python3 scripts/initial_analysis.py
python3 scripts/initial_visualization.py
```
## Data Dictionary 
### 1. Consumer Prie Index (CPI) Dataset 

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

### 2. Monthly Retail Trade Survey (MRTS) Dataset 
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

### 3. Civilian Unemployment Rate Dataset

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


## Data Cleaning 
Data cleaning was performed to address data quality issues and standardize the 3 economic datasets before integration. Since the datasets were obtained from different government sources, they contained different file formants, column structures, data representations, and measurement conventions. We implemented dataset-specific cleaning operations using Python and pandas in ```bash scripts/clean_data.py```. The original datasets were preserved in ```data/raw/```, while the cleaned datasets were saved in ```data/processed/```. 
### Consumer Price Index (CPI)
The original CPI dataset was from FRED contained 957 observations, including 1 missing CPI value from October 2025. First, we standardized the column names by converting them to lowercase and renaming observation_date and CPIAUCSL to date and cpi. We converted the date column into a datetime format and CPI values into numeric data types. This ensured that the dataset followed a consistent structure and that its values could be used in subsequent calculations. We them removed exact duplicates rand observation containing missing dates or CPI values. The missing October 2025 observation were excluded rather than replaced with an estimated value to avoid introducing unsupported information. We also validated that all retained CPI values were positive and that each reporting date appeared only once. Observations were sorted chronologically. After cleaning the CPI dataset contained 956 observations covering Jan 1947 to Spet 2026. These operations addressed missing data, inconsistent column naming, data type issues, and potential duplicate and invalid observations. 

### Monthly Retail Trade Survey
The original Census MRTS datasets contained 6,660 records representing multiple retail categories and statistical measures. These included monthly sales amounts, percentage changes, and other measurements that were not all relevant to our research question. to isolate comparable observations, we filtered the dataset using 4 conditions: data_type_code == "SM" to select monthly sales, category_code == "44X72" to select Retail Trade and Food services, seasonally_adj == "yes" to retain seasonally adjusted observations, and error_data == "no" to exclude error statistics. After filtering, we converted the time column into a standardized datetime format and converted cell-value into numeric values, renaming it sales_millions. We retained only the date and sales columns needed for integration. We then removed exact duplicates and observations with missing dates or sales values. We also checked for negative salves values and duplicate reporting dates before sorting the dataset chronologically. These operations reduced the dataset from 6,660 original records to 12 relevant monthly observations covering January through December 2025. This reduction resulted from selecting the statistical series relevant to our research question rather than treating unrelated records as data quality errors. Filtering ensured that the analysis used a consistent measure of seasonally adjusted monthly retail and food services sales in millions of dollars. 

### Civilian Unemployment Rate 
The original BLS unemployment dataset contained 33 monthly observations stored in a nested JSOn structure. We first verified that the API response was successful and extracted the LNS14000000 civilian unemployment rate series. We selected monthly observations using the period codes M01 through M12, excluding non monthly records. The year and month fields were combined into a standardized datetime column, and unemployment values were converted into numeric data types. During cleaning, we identified an unavailable unemployment value for October 2025, represented by a nonnumeric rather than a valid rate. We converted this value into a missing observation and removed it instead of replacing it with 0 or an estimated value. We also removed exact duplicate records, validated that retained unemployment rates fell between 0% and 100%, and check for duplicate reporting dates. Finally, the observations were sorted chronologically. After cleaning, the unemployment dataset contained 32 observations covering January 2024 through September 2026, excluding October 2025. These operations transformed the nested JSON response into a standardized tabular format and ensured that the retained observations contained valid numerical unemployment rates.  

### Overall Data Quality Improvements 
Across all 3 datasets, cleaning operations addressed 4 primary data quality dimensions: completeness, consistency, accuracy, and timeliness. Missing observations were identified and documented, inconsistent column names and date formats were standardized, and numerical values were converted into appropriate data types. Duplicate records and reporting dates were checked to present repeated observations from affecting subsequent analysis. Validation checks also identified nonpositive CPI values, negative retail sales values, and unemployment rates outside the expected range. The cleaned datasets were prepared for integration using a common monthly date attribute. Since October 2025 contained missing observations in both the CPI and unemployment datasets, it was excluded during integration through inner joins, leaving 11 complete monthly observations across all 3 datasets. The original raw files were preserved to maintain data traceability and allow the cleaning process to be reproduced by running python ```scripts/clean_data.py```

## Findings 
We conducted exploratory data analysis (EDA) to examine the relationships between the CPI, civilian unemployment rate and the retail sales during 2025. Using Python and Pandas, we developed ```scripts/initial_analysis.py``` to calculate summary statistics and Pearson correlation coefficients for the 3 economic indicators. The analysis used the integrated dataset containing 11 monthly observations, with October 2025 excluded because of missing observations in the CPI and unemployment datasets. The results were saved as summary_statistics.csv and correlations.csv in data/processed/. 
### Summary Statistics 
The summary statistics showed that the average CPI value across the 11 observations was 321.96, with values ranging from 318.96 and 326.03. The average unemployment rate was 4.26%, with a minimum of 4.0% and a maximum of 4.5%. Retail sales averaged approximately $695,433.36 million, ranging from $683,772 million to $706,264 million. These results provide an overview of the variation in each economic indicator throughout the observation period. 
### Correlation Analysis 
The Pearson correlation analysis identified positive relationships among all 3 economic indicators. CPI and retail sales had the strongest positive correlation at 0.88, indicating that higher CPI values generally coincided of 0.84. Additionally, unemployment and retail sales had a positive correlation of 0.73, suggesting that higher unemployment rates tended to coincide with higher retail sales during the observation period. These results indicate that the 3 economic indicators moved together to varying degrees throughout the year. However, the correlations represent associations within our sample and do not establish casual relationships. 

### Derived Economic Measures
To further explore the relationships between economic conditions and consumer spending, we expanded our starting analysis within the [initial analysis script](scripts/initial_analysis.py) to include `derived economic measures`. This was done through using the full [cleaned CPI dataset](data/processed/cpi_clean.csv), to calculate both month-over-month and year-over-year inflation rates. We also adjusted the nominal retail sales using the CPI metric to estimate the inflation-adjusted sales based on the baseline 1982–1984 dollars (which marks the CPI of 100) and calculated their month-over-month percentage growth.

This additional analysis allow us to examine the changes inn prices and actual consumer spending rather than relying only on the original CPI index and nominal retail sales values. The resulting [derived analysis dataset](data/processed/derived_analysis.csv), [change-based summary statistics](data/processed/change_summary_statistics.csv), and [change-based correlation matrix](data/processed/change_correlations.csv) are saved in the [processed data directory](data/processed/).

### Visualizations and Trends

Through our analysis five visualizations were generated through the script [initial visualization script](scripts/initial_visualization.py), to explore the relationships and trends of the original and derived economic indicators.

Here is an overview of those visualizations:

1. **[CPI vs. Retail Sales](figures/cpi_vs_sales.png):** A scatterplot comparing monthly CPI values with nominal retail sales.

2. **[Monthly Metric Trends](figures/monthly_metric_trends.png):** Three time-series plots showcasing the monthly CPI, unemployment rate, and retail sales throughout 2025 concurrently.

3. **[Inflation vs. Real Retail Sales Growth](figures/inflation_vs_real_sales.png):** A scatterplot comparing the year-over-year inflation rate with month-over-month inflation-adjusted retail sales growth.

4. **[Unemployment vs. Real Retail Sales Growth](figures/unemployment_vs_real_sales.png):** A scatterplot comparing the monthly unemployment rate with month-over-month inflation-adjusted retail sales growth.

5. **[Monthly Derived Economic Trends](figures/derived_economic_trends.png):** Three stacked time-series visualization comparing the year-over-year inflation, unemployment rate, and month-over-month real retail sales growth across 2025.

Overall, these derived visualizations provide additional perspective into the economic changes across the time period by examining inflation and inflation-adjusted spending rather than relying soley on the original index and nominal sales values without the added value context. The derived growth measures some un-useable observations because October did not have reported data and month-over-month growth requires a valid preceding observations (therefore November is impacted as well).

### Visualizations and Trends 
To further explore these relationships, we developed 2 visualizations using ```scripts/intial_visualization.py```. The first visualization, CPI vs Retail Sales (2025), is a scatterplot comparing monthly CPI values with retail sales. The upward pattern of the data points supports the strong positive correlation of 0.88 identified in our analysis. Although the overall relationship is positive, some monthly observations deviate from the general pattern. The second visualization, 2025 CPI, Unemployment, and Retail Sales Trend, compared the monthly movements of all 3 economic indicators throughout 2025. CPI generally increased over the year, rising from approximately 319 in January to 326 in December. Retail sales also increased overall, although they experiences fluctuations, including declines in February and May. Unemployment fluctuates between 4.0% and 4.5%, reaching its highest value in November before decreasing slightly in December. 


### Overall Interpretation 
Overall, our initial analysis positive association among CPI, unemployment, and retail sales, with the strongest relationships occurring between CPI and retail sales. The visualizations provide additional context by illustrating how these indicators changed throughout 2025. However, the findings are limited by the small sample size of 11 monthly observations and the restricted time coverage of the MRTS dataset. Additionally, CPI measures changes in the price level rather than the inflation rate directly. Further analysis using a longer time period and additional economic variables could help determine whether these relationships persist over time. 

## Future Work 
Throughout this project, we learned that integrating datasets from different government sources requires more than simply combining files. Each source uses different formats, structures, measurements conventions, and reporting periods, which makes data standardization and validation important before conducting analysis. We also learned the importance of documenting cleaning decisions, preserving original datasets, and accounting for missing observations rather than automatically replacing them with estimated values. These steps helped us develop a more consistent and reproducible data management workflow. One important lesson was the need to understand the meaning of each dataset before integrating it. For example, the Census Monthly Retail Trade Survey (MRTS) contains multiple retail categories and statistical measures, meaning that filtering must be based on the research question rather than simply selecting numerical observations. Similarly, source-provided special values and differences in seasonal adjustments require careful interpretation. We learned that date quality checks should consider the context of each dataset instead of treating every unusual value as an error. 
### Expanding Dataset Coverage 
One potential improvement would be to extend the analysis beyond the 2025 calendar year. Currently, the integrated dataset contains only 11 monthly observations. Although the API and unemployment datasets contain longer historical records, the limited retail sales coverage restricts the time period available for integration. Acquiring additional MRTS observations would allow us to examine economic relationships over multiple years and determine whether the patterns identified in our initial analysis remain consistent over time. 
### Improving the Analysis 
Another area for future work would be conducting more detailed statistical analysis. Out current analysis uses summary statistics and Pearson correlation to identify linear associations between CPI, unemployment, and retail sales. However, correlations alone do not explain how changed in one economic indicator relate to changes in another over time. Future analysis could examine percentage changes in CPI and retail sales rather than relying only on their index and sales levels. This would provide additional insight into the relationship between inflation and consumer spending. We could also investigate whether relationships differ across shorter and longer time periods. Additionally, future work could explore statistical methods such as regression analysis to examine the relationships among the 3 indicators while accounting for multiple variables. With a larger dataset, we could also investigate seasonal patterns, time trends, and potential time lags between changes in economic conditions and consumer spending. These approaches would provide a more detailed understanding of the relationships than our initial exploratory analysis. Any conclusions would still need to account for other economic factors and avoid unsupported casual interpretations. 
### Incorporating Additional Economic Indicators 
Our current project focuses on 3 economic measures: CPI, unemployment, and retail sales. Future work could incorporate additional indicators, such as interest rates, household income, consumer confidence, or personal consumption expenditures. Including these variables could provide a broader perspective on the economic conditions influencing consumer spending. It could also help us examine whether the relationship identified in our current analysis remain consistent when additional economic factors are considered. However, any new datasets would need to be evaluated for source reliability, measurement compatibility, date coverage, and data quality before integration. 
### Strengthening Data Quality and Reproducibility 
Finally, the project could be improved by expanding automated data quality checks and making the workflow easier to maintain. Our current scripts support programmatic data acquisition, SHA-256 integrity verification, data profiling, cleaning, integration, and exploratory analysis. Future improvements could include automating validation checks after each processing stage, monitoring changes in source datasets, and documenting updates when new observations become available.

Overall, this project established a reproducible foundation for examining relationships between economic indicators and consumer spending. The experience highlighted the importance of understanding source-specific data characteristics, making transparent preprocessing decisions, and considering limitations before interpreting results. With expanded data coverage, additional economic variables, and more advanced statistical analysis, future work could provide a more comprehensive understanding of how economic conditions relate to consumer spending over time. 

## Challenges 
One of the main challenges our team encountered was acquiring, cleaning, and integrating datasets from different government sources. Although all 3 datasets contained monthly economic information, they differed in formats, structures, and measurement methods. The CPI dataset from FRED was provided as a CSV, BLS unemployment data was returned in a nested JSON format, and the Census MRTS dataset contained multiple retail categories and statistical measures. These differences made it difficult to combine the datasets directly. To address this, we developed dataset-specific acquisition and cleaning procedures to standardize column names, date formats, and numerical values before integration. Another challenge involved identifying and handling missing observations. During data profiling, we identified one missing CPI value and one unavailable unemployment observation for October 2025. Rather than replacing these values with estimates, we chose to remove the incomplete observations to avoid introducing unsupported information. This created differences in data coverage across the datasets, which we addressed by using inner joins during integration. This ensured that only months available across all 3 datasets were retained, resulting in 11 complete monthly observations. The Census MRTS dataset presented additional challenges because it originally contained 6,660 records across different retail categories and statistical measures. We had to determine which observations were relevant to our research question and avoid combining unrelated measurements. We addressed this by filtering for monthly, seasonally adjusted Retail Trade and Food Services sales. Additionally, the dataset contained source-provided special values, including (S), Z and negative values. These values required careful interpretation because their meanings depended on the associated statistical measure. Rather than automatically treating them as errors, we documented them during profiling and considered their context. Another challenge was determining whether the 3 datasets were sufficiently compatible for meaningful analysis. Although they shared a monthly time dimension, their coverage periods and seasonal adjustments methods differed. CPI and unemployment provided longer historical records, while the selected MRTS dataset covered only January through December 2025. These differences limited the period available for integration and required us to consider comparability when interpreting results. Finally, our analysis was limited by the small sample size of 11 monthly observations. Although we identified positive correlations among the three economic indicators, the limited date coverage made it difficult to determine whether these relationships represented longer-term patterns. We therefore focused on exploratory analysis and avoided drawing unsupported casual conclusions. Overall, these challenges highlights the importance of understand source-specific data characteristics, documenting preprocessing decisions, and validating datasets before integration. 

## References 
U.S. Bureau of Labor Statistics. (n.d.). Labor force statistics from the Current Population Survey: Civilian unemployment rate (LNS14000000). https://www.bls.gov/cps/

U.S. Census Bureau. (n.d.). Monthly Retail Trade Survey (MRTS). https://www.census.gov/retail/index.html

Federal Reserve Bank of St. Louis. (n.d.). Consumer Price Index for All Urban Consumers: All Items in U.S. City Average (CPIAUCSL). FRED. https://fred.stlouisfed.org/series/CPIAUCSL


## Quick Access Links

### Analysis and Visualization

**Analysis Scripts**
- [Initial Analysis Script](scripts/initial_analysis.py)
- [Initial Visualization Script](scripts/initial_visualization.py)

**Processed Datasets**
- [Integrated 2025 Dataset](data/processed/integrated.csv)
- [Derived Analysis Dataset](data/processed/derived_analysis.csv)
- [Summary Statistics](data/processed/summary_statistics.csv)
- [Level-Based Correlation Matrix](data/processed/correlations.csv)
- [Change-Based Summary Statistics](data/processed/change_summary_statistics.csv)
- [Change-Based Correlation Matrix](data/processed/change_correlations.csv)

**Generated Visualizations**
- [CPI vs. Retail Sales Scatterplot](figures/cpi_vs_sales.png)
- [Monthly CPI, Unemployment, and Sales Trends](figures/monthly_metric_trends.png)
- [Inflation vs. Real Retail Sales Growth](figures/inflation_vs_real_sales.png)
- [Unemployment vs. Real Retail Sales Growth](figures/unemployment_vs_real_sales.png)
- [Monthly Derived Economic Trends](figures/derived_economic_trends.png)

### Pipeline and Documentation

- [Run the Complete Workflow](scripts/run_all.py)
- [Data Cleaning Log](cleaning_log.md)
- [Data Quality Report](data_quality.md)
- [Integration Schema](integration_schema.md)
- [Project Plan](ProjectPlan.md)
- [Project Status Report](StatusReport.md)
