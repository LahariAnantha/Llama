
"""Initial Data Analysis"""
"""Completed by Ananya Kavatekar"""

from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parents[1]
processed = root / "data" / "processed"

# Loading in the integrated dataset from the previous step
integrated = pd.read_csv(processed / "integrated.csv", parse_dates=["date"])

# EDA - data summarizations
eda_vars = ["cpi", "unemployment_rate", "sales_millions"]

summary = integrated[eda_vars].describe().round(2)
correlations = integrated[eda_vars].corr().round(2)

print("\nSummary Statistics:")
print(summary)

print("\nCorrelations:")
print(correlations)

# Saving analysis results to csv within the data/processed folder 
summary.to_csv(processed / "summary_statistics.csv")
correlations.to_csv(processed / "correlations.csv")

### Added in-depth analysis -> file name kept as initial_analysis.py still to ensure all pipelines are functional
## modularity is still retained as this file will only include analyses

## inflations rate is derived from the cpi -> calculating the monthly inflation rates from figure


cpi_history = pd.read_csv(
    processed / "cpi_clean.csv",
    parse_dates=["date"] # automatically makes date column datetime for easy sequencing
)

# sorting the the data by the month published
cpi_history = cpi_history.sort_values("date").set_index("date").asfreq("MS")

# adding monthyly inflation

## the fill=None ensures that pandas does not care forward prior observations if missing values are found
cpi_history["monthly_inflation_pct"] = (cpi_history["cpi"].pct_change(fill_method=None) * 100)

# yearly inflation
cpi_history["year_on_year_inflation_pct"] = (cpi_history["cpi"].pct_change(periods=12, fill_method=None) * 100)

## integrated months may have removed some months due to inner merge conflicts -> bring those back
analysis = integrated.sort_values("date").set_index("date").asfreq("MS")

# Adjusting the nominal retail sales for inflation
# Express real sales in 1982-84 dollars which is the baseline (cpi = 100) values
analysis["sales_cpi_baseline_millions"] = analysis["sales_millions"] / (analysis["cpi"] / 100)

# Calculate monthly growth in inflation-adjusted sales
analysis["sales_growth_pct"] = (analysis["sales_cpi_baseline_millions"].pct_change(fill_method=None) * 100)

# Add calculated inflation measures to the analysis dataset
analysis = analysis.join(cpi_history[["monthly_inflation_pct", "year_on_year_inflation_pct"]])

analysis = analysis.reset_index()

# Save derived analysis dataset
analysis.to_csv(processed / "derived_analysis.csv", index=False)

## display analysis summary statistics from this derieved analysis dataset

# Descriptive statistics and correlations for derived variables
evaluation_metrics = [
    "monthly_inflation_pct",
    "year_on_year_inflation_pct",
    "unemployment_rate",
    "sales_growth_pct"
]

inflation_change_summary = analysis[evaluation_metrics].describe().round(3)
inflation_change_correlations = analysis[evaluation_metrics].corr().round(3)

print("\nChange-Based Summary Statistics:")
print(inflation_change_summary)

print("\nChange-Based Correlations:")
print(inflation_change_correlations)

# Saving new analysis summary statistics as a csv in the processed folder
inflation_change_summary.to_csv(processed / "change_summary_statistics.csv")

inflation_change_correlations.to_csv(processed / "change_correlations.csv")

print("\nDerived analysis completed successfully!")