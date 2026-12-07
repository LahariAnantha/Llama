"""Task 6: Data Visualization"""
"""Completed by Ananya Kavatekar"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

root = Path(__file__).resolve().parents[1]
processed = root / "data" / "processed"
figures = root / "figures"
figures.mkdir(exist_ok=True)

# Loading in the integrated dataset from prior steps
integrated = pd.read_csv(processed / "integrated.csv", parse_dates=["date"])

# Viz - Consumer Price Index vs Retail Sales
plt.scatter(integrated["cpi"], integrated["sales_millions"])

plt.xlabel("Consumer Price Index (CPI)")
plt.ylabel("Retail Sales (Millions of Dollars)")
plt.title("CPI vs Retail Sales (2025)")

plt.tight_layout()
plt.savefig(figures / "cpi_vs_sales.png")
plt.close()

# Viz - Unemployment rate vs Retail Sales
# turning the date column into an index, force the dataset to have only 1 row for the start of each month present
month_start = integrated.set_index("date").asfreq("MS")

axes = month_start.plot(
    subplots=True,
    figsize=(10, 8),
    marker="o",
    legend=False
)

axes[0].set_ylabel("CPI")
axes[1].set_ylabel("Unemployment (%)")
axes[2].set_ylabel("Sales ($ millions)")
axes[2].set_xlabel("Month")

plt.suptitle("2025 CPI, Unemployment, and Retail Sales Trend")
plt.tight_layout()
plt.savefig(figures / "monthly_metric_trends.png")
plt.close()

## Added visualizations for the inflations rates and consumer spending derived data from the new analysis


# Loading the derived analysis dataset created by scripts / inital_analysis.py  housed in processed / derived_analysis.py
analysis = pd.read_csv(processed / "derived_analysis.csv",parse_dates=["date"])

# scatter plot visualization functions
def create_scatter(x, y, xlabel, ylabel, title, filename):
    # droping all rows with NA values (safety precaussion -> most likely no NAs)
    data = analysis.dropna(subset=[x, y])

    plt.figure()
    plt.scatter(data[x], data[y])

    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.title(title)
    # ensures there are no cut offs in the text is the visualization by mananging the padding
    plt.tight_layout()
    plt.savefig(figures / filename)
    plt.close()


# using the scatter plot function with the derieved dataset to create the Inflation vs Real Retail Sales Growth visulization
create_scatter(
    "year_on_year_inflation_pct",
    "sales_growth_pct",
    "Year-over-Year Inflation (%)",
    "Real Retail Sales Growth (%)",
    "Inflation vs Real Retail Sales Growth (2025)",
    "inflation_vs_real_sales.png"
)

# Unemployment vs Real Retail Sales Growth
create_scatter(
    "unemployment_rate",
    "sales_growth_pct",
    "Unemployment Rate (%)",
    "Real Retail Sales Growth (%)",
    "Unemployment vs Real Retail Sales Growth (2025)",
    "unemployment_vs_real_sales.png"
)


# Monthly trends of derived economic indicator metrics
variables = [
    ("year_on_year_inflation_pct", "Inflation (%)"),
    ("unemployment_rate", "Unemployment (%)"),
    ("sales_growth_pct", "Real Sales Growth (%)")
]

# sharex=True makes sure the axis is locked so all stacked figures they are aligned to the same date range
fig, axes = plt.subplots(3, 1, figsize=(10, 9), sharex=True)

for ax, (column, label) in zip(axes, variables):
    ax.plot(analysis["date"], analysis[column], marker="o")
    ax.set_ylabel(label)
    # addition to make graph comparision easier
    ax.grid(True, alpha=0.3)

axes[2].xaxis.set_major_formatter(mdates.DateFormatter("%b"))
axes[0].set_title("Year-over-Year Inflation")
axes[1].set_title("Unemployment Rate")
axes[2].set_title("Real Retail Sales Growth")
axes[2].set_xlabel("Month")

plt.suptitle("Monthly Economic Trends (2025)")
plt.tight_layout()
plt.savefig(figures / "derived_economic_trends.png")
plt.close()

print("\nAll visualizations generated successfully!")